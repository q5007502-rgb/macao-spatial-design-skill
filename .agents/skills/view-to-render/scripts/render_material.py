"""Composite a source-image edit inside a mask and verify the resulting PNG."""

import argparse
import hashlib
import json
import os
import tempfile
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageOps, __version__ as pillow_version


def read_source(path):
    with Image.open(path) as image:
        if image.format not in {"PNG", "JPEG"}:
            raise ValueError("Source must be a readable PNG or JPEG.")
        oriented = ImageOps.exif_transpose(image)
        has_alpha = "A" in oriented.getbands() or "transparency" in oriented.info
        return oriented.convert("RGBA" if has_alpha else "RGB")


def read_mask(path, size):
    if path.suffix.lower() != ".json":
        with Image.open(path) as image:
            if image.format != "PNG" or image.mode not in {"1", "L"} or image.size != size:
                raise ValueError("Mask must be a grayscale PNG at source dimensions.")
            return image.convert("L")

    spec = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(spec, dict) or spec.get("size") != list(size):
        raise ValueError("Polygon coordinates must specify the exact source size.")
    mask = Image.new("L", size)
    draw = ImageDraw.Draw(mask)
    for key, fill in (("paint", 255), ("protect", 0)):
        polygons = spec.get(key, [])
        if not isinstance(polygons, list):
            raise ValueError(f"{key} must be a list of polygons.")
        for polygon in polygons:
            if not isinstance(polygon, list) or len(polygon) < 3:
                raise ValueError("Each polygon needs at least three vertices.")
            for point in polygon:
                if (not isinstance(point, list) or len(point) != 2
                    or any(type(v) is not int or not 0 <= v < limit for v, limit in zip(point, size))):
                    raise ValueError("Polygon vertices must be in-bounds integer source pixels.")
            draw.polygon([tuple(point) for point in polygon], fill=fill)
    return mask


def composite(source, candidate, mask):
    if candidate.size != source.size:
        expected = round(candidate.width * source.height / source.width)
        if abs(expected - candidate.height) > 1:
            raise ValueError("Candidate aspect ratio differs from the source crop.")
        candidate = candidate.resize(source.size, Image.Resampling.LANCZOS)
    result = Image.composite(candidate.convert("RGB"), source.convert("RGB"), mask)
    if source.mode == "RGBA":
        result.putalpha(source.getchannel("A"))
    return result


def write_checked(source, output, mask, result):
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=output.parent, suffix=".png", delete=False) as handle:
        candidate = Path(handle.name)
    try:
        result.save(candidate, format="PNG")
        with Image.open(candidate) as decoded:
            decoded.load()
            if decoded.format != "PNG" or decoded.size != source.size or decoded.mode != source.mode:
                raise ValueError("Result failed PNG format, size or mode verification.")
            if source.mode == "RGBA" and ImageChops.difference(
                source.getchannel("A"), decoded.getchannel("A")
            ).getbbox():
                raise ValueError("Result changed the source alpha channel.")
            changed = ImageChops.difference(source.convert("RGB"), decoded.convert("RGB"))
            red, green, blue = changed.split()
            changed = ImageChops.lighter(ImageChops.lighter(red, green), blue)
        outside = mask.point([255] + [0] * 255)
        if ImageChops.multiply(changed, outside).getbbox():
            raise ValueError("Result changed pixels outside the material mask.")
        total = source.width * source.height
        changed_count = total - changed.histogram()[0]
        if not changed_count:
            raise ValueError("The result has no visible material change.")
        if output.exists():
            raise ValueError(f"Output already exists: {output}")
        os.link(candidate, output)
        return {"outside_mask_changed": 0, "changed_pixels": changed_count,
                "protected_pixels": outside.histogram()[255], "alpha_preserved": True}
    finally:
        candidate.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--mask", type=Path, required=True)
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.output.suffix.lower() != ".png" or args.output.resolve() in {
            args.source.resolve(), args.mask.resolve(), args.candidate.resolve()
        }:
            raise ValueError("Use a new output path with the .png extension.")
        if args.output.exists():
            raise ValueError(f"Output already exists: {args.output}")
        with args.source.open("rb") as file:
            source_hash = hashlib.file_digest(file, "sha256").hexdigest()
        source = read_source(args.source)
        candidate = read_source(args.candidate)
        mask = read_mask(args.mask, source.size)
        if source.mode == "RGBA":
            visible = source.getchannel("A").point([0] + [255] * 255)
            mask = ImageChops.multiply(mask, visible)
        if not mask.getbbox():
            raise ValueError("The material mask has no visible target pixels.")
        result = composite(source, candidate, mask)
        checks = write_checked(source, args.output, mask, result)
    except (OSError, ValueError, TypeError) as error:
        parser.exit(1, f"Render failed: {error}\n")
    print(json.dumps({
        "tool": f"Pillow {pillow_version}",
        "source": str(args.source), "source_sha256": source_hash,
        "mask": str(args.mask), "candidate": str(args.candidate), "output": str(args.output),
        "size": source.size, **checks,
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
