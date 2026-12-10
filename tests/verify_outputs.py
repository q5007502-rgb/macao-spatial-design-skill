"""Verify archived PNG outputs against their edit baselines and shared mask."""

import hashlib
import json
from pathlib import Path
import sys

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".agents/skills/view-to-render/scripts"))
from render_material import read_mask, read_source


def digest(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def verify(source_name, output_name, mask_name):
    source_path = ROOT / source_name
    output_path = ROOT / output_name
    with Image.open(output_path) as encoded:
        if encoded.format != "PNG":
            raise ValueError(f"Expected PNG: {output_name}")

    source = read_source(source_path)
    output = read_source(output_path)
    if source.size != output.size or source.mode != output.mode:
        raise ValueError(f"Source dimensions or channels differ: {output_name}")

    mask = read_mask(ROOT / mask_name, source.size)
    protected = mask.point([255] + [0] * 255)
    difference = ImageChops.difference(source.convert("RGB"), output.convert("RGB"))
    red, green, blue = difference.split()
    rgb_change = ImageChops.lighter(ImageChops.lighter(red, green), blue)
    outside = ImageChops.multiply(rgb_change, protected)
    outside_changed = source.width * source.height - outside.histogram()[0]
    changed = source.width * source.height - rgb_change.histogram()[0]
    alpha_preserved = source.mode != "RGBA" or (
        source.getchannel("A").tobytes() == output.getchannel("A").tobytes()
    )
    if outside_changed or not changed or not alpha_preserved:
        raise ValueError(f"Output failed mask or channel verification: {output_name}")
    return {
        "source": source_name,
        "source_sha256": digest(source_path),
        "output": output_name,
        "output_sha256": digest(output_path),
        "mask": mask_name,
        "dimensions": list(output.size),
        "changed_pixels": changed,
        "protected_pixels": protected.histogram()[255],
        "outside_mask_changed": outside_changed,
        "alpha_preserved": alpha_preserved,
    }


def main():
    mask = "examples/requests/center-left-facade.json"
    first = "examples/output/t1-original-finish.png"
    second = "examples/output/urban_elevation_t2-muted-terracotta.png"
    results = {
        "t1": verify("examples/input/urban_elevation_input.png", first, mask),
        "t2": verify(first, second, mask),
    }
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
