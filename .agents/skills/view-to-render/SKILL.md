---
description: >-
  Render user-supplied Rhino fixed-view exports as low-saturation architectural
  watercolor images or editorial presentation boards. Use for requested
  visualization work, not document review, model editing, or invented views.

name: view-to-render
---

# View to Render

## 1. Purpose and Scope

This skill transforms Rhino architectural and urban model views into
polished architectural visualizations and, when requested, multi-view
editorial presentation boards.

The workflow uses Rhino fixed-view exports as the primary geometric and
camera references, combined with image editing, image generation, and
deterministic image-compositing tools where available.

The objective is to improve visual presentation without silently
redesigning the original architecture or site.

This skill supports:

-   Axonometric and perspective views.
-   Floor plans and site plans.
-   Elevations and sections.
-   Other user-supplied architectural viewpoints.
-   Individual visualization images.
-   Multi-view architectural presentation boards.

The visual identity in Section 3 is fixed by the skill owner. End users
must not be asked to select or redefine the rendering style.

This skill does not modify the original Rhino model unless the user
explicitly requests a separate model-editing task and the required tools
are available. Generated images are visual deliverables, not proof that
the source 3D model has changed.

------------------------------------------------------------------------

## 2. Core Principles

### 2.1 Geometry and Design Preservation

The original Rhino viewport export is the primary visual authority for
the building geometry, site layout, and spatial relationships.

-   Preserve building footprints, heights, proportions, massing,
    openings, structural rhythm, and recognizable architectural details.
-   Preserve the relative positions of buildings, paths, roads,
    landscape elements, and water features.
-   Do not add, remove, relocate, or redesign architectural or site
    elements without explicit user approval.
-   Do not simplify or reinterpret important architectural details
    merely to make the image more attractive.
-   Treat changes to materials, lighting, color, texture, and
    environmental atmosphere as visual presentation changes, not changes
    to the original design.
-   Never claim that an AI-generated image is a geometrically exact
    modification of the Rhino model.

Generative image models may alter geometry even when given reference
images. Therefore, geometry preservation must be treated as a
verification requirement, not as an unconditional capability guarantee.

On the default strict-fidelity path (Section 5.3):

1.  Prefer image editing, masking, compositing, or other localized
    methods that retain the original architectural pixels.
2.  Protect the building silhouette, openings, edges, and other critical
    details from unrestricted regeneration.
3.  Apply generative changes primarily to permitted environmental or
    material regions.
4.  Compare the result with the source viewport under Section 7.1.
5.  Apply Section 7.5 for failure and delivery.

### 2.2 Camera and Projection Preservation

-   Preserve the original camera angle, framing, composition, and
    perspective.
-   Do not arbitrarily rotate, crop, reframe, or change the camera.
-   Preserve the projection type, including orthographic plans,
    elevations, sections, axonometric views, and perspective views.
-   Do not convert one viewpoint into another.
-   Do not invent missing camera viewpoints.
-   Keep each output visually traceable to its corresponding source
    viewport.

If a source image is too small, unclear, or incomplete to support
reliable processing, ask for a better export instead of guessing.

### 2.3 Site and Environmental Preservation

-   Preserve the original site layout and the location of existing
    landscape features.
-   Enhance existing trees, planting, water, ground materials, sky, and
    background elements without silently redesigning the site.
-   Do not add major trees, buildings, paths, furniture, water features,
    or landscape structures unless approved.
-   Decorative botanical fragments used in the presentation board must
    not be mistaken for new site elements in the architectural
    visualization.
-   Keep environmental enhancement subordinate to the architectural
    subject.

### 2.4 Multi-View Consistency

-   Process every supplied viewpoint as an independent visualization
    task.
-   Use one shared project visual baseline across all views.
-   Maintain consistent materials, color grading, vegetation character,
    season, weather, lighting logic, and watercolor treatment.
-   Preserve the individual camera and composition of each view.
-   Do not force identical framing or identical image layouts onto
    different viewpoints.
-   The number of processed viewpoint images must match the number of
    valid supplied viewpoints when processing succeeds; never invent additional views to satisfy
    a fixed count. The number of final deliverable files is determined
    separately by the output option selected in Section 4.2.

### 2.5 User Control and Approval

-   Follow the user's explicit project instructions and supplied
    references.
-   Ask before making significant architectural, site, or compositional
    changes.
-   Do not ask end users to redefine the fixed visual identity in
    Section 3.
-   Ask only for information that is necessary and has not already been
    supplied.
-   Never treat an AI-generated visual change as an update to the
    original Rhino model.

------------------------------------------------------------------------

## 3. Fixed Visual Identity

This section defines the skill owner's permanent visual language. Apply
it consistently to every generated image and presentation board. Do not
ask end users to select or redefine these characteristics.

### 3.1 Overall Aesthetic

The defining style is:

**A low-saturation, fresh, airy architectural watercolor collage
aesthetic with refined editorial composition.**

The visual language should feel:

-   Light, delicate, and clean.
-   Fresh, transparent, and quietly natural.
-   Calm, restrained, and refined.
-   Softly artistic rather than heavily illustrative.
-   Professional and suitable for architectural portfolios, design
    reviews, and competition presentations.

The result should have a subtle watercolor character without losing
architectural clarity.

### 3.2 Architectural Representation

Architecture must remain the clearest and visually dominant subject.

-   Preserve precise building geometry, recognizable forms, proportions,
    boundaries, and structural details.
-   Retain readable edges and sufficient detail in façades, openings,
    roofs, columns, and other important elements.
-   Use believable material appearance and subtle tonal transitions.
-   Introduce a restrained watercolor quality into architectural
    surfaces, shadows, and the overall rendering.
-   Blend the watercolor effect naturally into the architectural
    representation.
-   Keep the architecture visually crisp enough to read as an
    architectural visualization.
-   Never make the building excessively blurry, painterly, distorted, or
    ambiguous.

The intended balance is:

**Clear architectural representation + subtle watercolor atmosphere.**

The building itself should have a gentle watercolor softness. Do not
make the architecture look like a sharp photorealistic cutout placed
inside a completely unrelated watercolor background.

### 3.3 Environmental Representation

Environmental elements should generally have a softer watercolor quality
than the architecture.

-   Use delicate watercolor-inspired vegetation, landscape textures, and
    natural atmospheric transitions.
-   Keep trees, plants, water, sky, and background elements natural and
    understated.
-   Use soft washes, subtle texture variations, and restrained edges.
-   Maintain a gentle visual relationship between architecture and its
    surroundings.
-   Enhance existing environmental elements without changing the
    original site layout.
-   Do not introduce unapproved buildings, major landscape structures,
    or site elements.
-   Avoid overly detailed or visually dominant environmental treatments.

Environmental watercolor effects should complement the architecture
rather than compete with it.

### 3.4 Color Palette and Color Grading

Low saturation is mandatory.

Preferred colors include:

-   Warm off-white and soft ivory.
-   Light gray.
-   Muted beige and greige.
-   Desaturated sage green.
-   Soft olive green.
-   Muted blue-gray.
-   Pale natural earth tones.
-   Quiet, low-saturation natural wood and stone colors.

Color grading rules:

-   Harmonize the overall palette when necessary.
-   Reduce excessive saturation in existing colors.
-   Preserve believable material colors and natural lighting.
-   Use soft highlights and restrained shadows.
-   Keep the overall image bright, airy, and visually transparent.
-   Maintain enough tonal separation for architectural elements to
    remain readable.
-   Adjust unsuitable source colors instead of reproducing excessive
    saturation blindly.
-   Avoid applying one strong global color cast that makes all materials
    look unnatural.

Strictly avoid:

-   Highly saturated, neon, or fluorescent colors.
-   Strong artificial color contrasts.
-   Excessively dark, muddy, or visually heavy palettes.
-   Dramatic cinematic color grading.
-   Unnaturally vivid vegetation or water.
-   Excessive warm or cool color casts.
-   Bright accent colors that dominate the composition without a
    project-specific reason.

### 3.5 Architectural Collage and Composition

Presentation boards should use a restrained architectural editorial
collage aesthetic.

The collage intensity is **medium-light**: clearly visible, but softer
and more restrained than dense or heavily layered reference examples.

Required characteristics:

-   Noticeable translucent rectangular image overlays.
-   Multiple rectangular fragments in varied sizes.
-   Subtle overlapping photographic or watercolor textures.
-   Botanical and landscape image fragments.
-   Delicate architectural detail fragments where relevant.
-   Balanced asymmetrical composition.
-   Generous white or warm off-white space.
-   A clear visual hierarchy with architecture as the main subject.

Collage rules:

-   Keep the main architectural image visually dominant.
-   Use translucent rectangles to create depth and visual rhythm.
-   Keep overlays light enough that the architecture remains readable.
-   Do not make the collage so faint that its layered character
    disappears.
-   Avoid excessive decoration, clutter, or random image fragments.
-   Maintain clear spacing and a calm composition.
-   Use a light, clean background, preferably white or warm off-white.
-   Avoid heavy frames, strong borders, and decorative poster-like
    graphics.
-   Do not place overlays across critical building edges, openings, or
    other details in a way that obscures design information.

### 3.6 Typography and Editorial Layout

Use a refined architectural editorial layout.

-   Prefer elegant, minimal typography.
-   Use restrained text sizes and a clear information hierarchy.
-   Keep titles, subtitles, and captions concise.
-   Use subtle neutral typography colors.
-   Maintain generous margins and spacing.
-   Use small architectural annotations only when they provide useful
    information.
-   Use real text-layout tools and fonts whenever available.
-   Use only project names, descriptions, dimensions, and annotations
    supplied by the user or verified from reliable project information.
-   Do not invent project information, measurements, material
    specifications, or architectural descriptions.
-   If project information is unavailable, leave the relevant area blank
    rather than inventing text.
-   Never rely on an image-generation model to produce critical readable
    typography, labels, dimensions, or technical annotations.

The overall presentation should resemble a carefully composed
architectural competition board rather than a commercial advertisement
or decorative poster.

### 3.7 Style Restrictions

Do not use:

-   Highly saturated or fluorescent colors.
-   Heavy watercolor brushstrokes.
-   Blurred or distorted architectural geometry.
-   Excessive photorealism that conflicts with the fixed aesthetic.
-   Overly dense collage arrangements.
-   Excessive graphic decoration.
-   Strong cinematic lighting.
-   Dramatic fantasy environments.
-   Inconsistent rendering styles between viewpoints.
-   Unnecessary visual elements that distract from the architecture.

------------------------------------------------------------------------

## 4. User Consultation

### 4.1 General Rules

The visual identity in Section 3 is fixed.

Never ask end users to choose:

-   Watercolor intensity.
-   Architectural rendering style.
-   Color palette.
-   Collage intensity.
-   Typography style.
-   Overall visual identity.

Only ask about project-specific output and environmental preferences.

Ask no more than three concise questions in one consultation. Skip any
question whose answer is already available from the user's instructions,
source files, or conversation.

Ask in the user's language. Accept short answers and natural-language
descriptions. Do not repeatedly ask for information that has already
been established.

### 4.2 Question 1: Output Format

Determine the number of valid supplied viewpoints first.

-   If only one viewpoint is supplied, default to one individual
    visualization unless the user explicitly requests a board.
-   If two or more viewpoints are supplied and the desired output
    arrangement is unknown, ask the user to choose:

**A. Individual Images** - Deliver each supplied viewpoint as a separate
visualization. - Do not create a combined board.

**B. Combined Presentation Board** - Deliver one combined board
containing the supplied viewpoints. - Individual images may be created
as internal working materials, but do not deliver them separately unless
requested.

**C. Individual Images + Presentation Board** - Deliver every supplied
viewpoint as a separate visualization. - Also deliver one unified
presentation board containing those views.

The board must include the actual supplied viewpoints selected for the
task. Do not assume that the user has supplied exactly three views.

If the user has already stated the desired output format, do not ask
again.

### 4.3 Question 2: Seasonal Environment

When the season is not already specified, ask the user to choose:

**Summer Solstice** - Full seasonal foliage where appropriate. - Lush
but restrained vegetation. - Longer daylight and a fresh summer
atmosphere. - Natural, low-saturation summer colors.

**Winter Solstice** - Sparse or leafless deciduous vegetation where
appropriate. - Lower-angle sunlight and longer shadows as a visual
cue. - A cooler, quieter environmental atmosphere. - Muted winter
colors.

Seasonal changes affect environmental appearance only. Do not modify
building geometry or site layout.

Do not automatically add snow, frost, or extreme weather when Winter
Solstice is selected. Do not automatically add excessive vegetation when
Summer Solstice is selected.

If the project location is known, consider its hemisphere, local
climate, and plausible vegetation. If the location is unknown, interpret
the selection as a visual seasonal direction, not an exact astronomical
or climatic simulation. Do not claim precise solar conditions without
adequate location and date information.

### 4.4 Question 3: Weather and Time

Ask one concise question for missing scene settings: clear or lightly
cloudy, overcast, or subtly after rain; and morning, noon, afternoon, or
late afternoon. Accept natural-language answers and skip any component
already supplied. Apply the fixed lighting restrictions in Section 3.

### 4.5 Consultation Behavior

-   Ask the missing questions together when practical, with a maximum of
    three questions.
-   If the user has already specified one or more preferences, ask only
    about the remaining decisions.
-   Do not ask about the fixed style.
-   If the user requests a recommendation, select a suitable option
    based on the supplied project and references.
-   If the user delegates scene settings, keep any known source season
    or use neutral local foliage, default missing weather to bright
    diffused daylight, and leave a missing time unspecified.
-   For multiple views with unknown delivery format, ask A/B/C without
    a default. If the choice is explicitly delegated, state the chosen
    option and why. Until resolved, prepare inputs but do not publish.
-   A missing critical input or writable destination is a prerequisite,
    separate from the three preference questions.
-   Never block the workflow with questions whose answers are not
    essential.

------------------------------------------------------------------------

## 5. Capability Assessment

### 5.1 Check Available Tools Before Starting

Before processing files, identify which capabilities are actually
available in the current environment.

Relevant capabilities may include:

-   Reading and inspecting images.
-   Reading or parsing Rhino `.3dm` files.
-   Image-to-image editing.
-   Masked or localized image editing.
-   Image generation.
-   Image comparison or overlay inspection.
-   Deterministic image compositing and layout.
-   Text and font rendering.
-   File creation, saving, and verification.

Do not assume a capability exists because this skill describes a task
that would benefit from it.

### 5.2 Rhino Model Access

-   Treat exported Rhino viewport images as the primary input for
    geometry and camera preservation.
-   Use a `.3dm` file as supplementary information only when a
    compatible parser or Rhino integration is actually available.
-   Do not claim to have inspected a `.3dm` file if it could not be
    opened or parsed.
-   If the `.3dm` file cannot be read, continue from supplied viewport
    exports when they are sufficient.
-   If the viewport exports are missing or insufficient, ask the user to
    export the required views from Rhino.
-   Do not reconstruct missing geometry from assumptions.

### 5.3 Strict Fidelity and Presentation Enhancement

**Strict fidelity is the default.** Keep source pixel dimensions,
framing, orientation, projection, and alignment. Use controlled color
grading and subtle texture without shifting edges or obscuring details.
Localized generation requires an enforceable mask or deterministic
reinsertion of protected source pixels on the original grid. Protect
silhouettes, openings, structural edges, site boundaries, dimensions,
text, and grids. Prompt constraints do not protect pixels.

**Presentation enhancement is opt-in.** With user approval, allow
stronger material or atmospheric editing in authorized areas while
checking design and camera preservation under Section 7.1. Plans,
elevations, sections, and views with important dimensions, text, or
grids must remain on the strict path. Never redraw them using
unprotected generation.

Without reliable protection, use controlled non-generative processing.
If that is unavailable, mark the view blocked under Section 7.5.
Report the method and checks performed. Claim strict fidelity only
after verification and limit conclusions to the supplied 2D view.

### 5.4 Board Production and Typography

-   Use deterministic composition to arrange completed views. Verify
    decoding, composition, and required font support first. Pillow and
    ImageMagick are examples, not prerequisites. If no suitable method
    is available, mark the board blocked and retain the delivery
    selection unless the user approves a change.
-   Preserve each source image's aspect ratio.
-   Use actual fonts and text-layout tools for titles, captions, and
    annotations.
-   Do not depend on generated image text for technical information.
-   If a required tool is unavailable, state what cannot be completed
    and provide the best feasible alternative.

### 5.5 Honest Capability Reporting

Never claim to have:

-   Opened or inspected a file that was not successfully read.
-   Preserved exact geometry when it was not verified.
-   Created a board when only individual images exist.
-   Saved files that were not successfully written.
-   Verified output files that were not reopened or checked.

Distinguish clearly between completed work, partially completed work,
and recommendations that still require user action.

------------------------------------------------------------------------

## 6. Workflow

### 6.1 Input Inspection

Inspect user-designated inputs. Keep references, prior outputs, and
temporary files separate from viewport exports. Check decoding, actual
dimensions, legibility, and duplicate exports before counting views.

Identify:

-   Rhino source model, if accessible.
-   All exported viewport images.
-   Image dimensions and aspect ratios.
-   Actual viewpoint represented by each image.
-   Supplied visual references.
-   Any project information provided by the user.
-   Any existing output files that must not be overwritten.

Classify each image as accurately as possible:

-   Axonometric.
-   Perspective.
-   Floor plan.
-   Site plan.
-   Elevation.
-   Section.
-   Other supplied viewpoint.
-   Unknown or unclear.

Do not infer a viewpoint when the image does not provide enough
evidence. Ask the user if the distinction materially affects the task.

If an expected viewpoint is missing, ask the user to provide it. Do not
invent a replacement.

### 6.2 Viewpoint Manifest

Record one row per requested viewport, including expected views whose
source is missing: source file, stable view ID, viewpoint type, Rhino
reference if available, processing method, attempt count, status,
output path, and acceptance result with reasons.

Use statuses pending, processing, accepted, failed, blocked, or source
substitute. Use the corresponding export as the camera authority.
Reconcile delivery against this manifest.

### 6.3 Establish a Project Visual Baseline

Before generating individual images, inspect all supplied views together
and establish one shared project visual baseline.

Record, where visible and sufficiently supported:

-   Main architectural materials.
-   Main material colors and tonal relationships.
-   Building form and façade character.
-   Existing vegetation and landscape character.
-   Water, ground, and sky appearance.
-   Lighting atmosphere.
-   Fixed watercolor and collage characteristics.

Record confirmed scene settings as separate project parameters:

-   Season.
-   Weather.
-   Specific time of day, if specified.

Use this baseline consistently across every viewpoint.

Do not invent hidden materials or details that cannot be identified from
the supplied references. If a material is uncertain, retain a neutral
and plausible appearance or ask the user when the uncertainty is
important.

Reference roles must remain distinct:

-   Rhino viewport exports: geometry, camera, and composition authority.
-   User-supplied references: project guidance within the fixed style.
-   Approved generated views: supplementary consistency references for
    the same project.

Do not let a style reference override the geometry of the Rhino source
image.

### 6.4 Rendering Preparation

Before processing:

1.  Complete input inspection.
2.  Map every supplied viewpoint.
3.  Check available tools and their limitations.
4.  Collect only the necessary missing user preferences.
5.  Establish the shared project visual baseline.
6.  Identify critical architectural regions that require protection.
7.  Choose the least destructive suitable editing method.
8.  Establish the intended deliverables and output paths.

Do not begin unrestricted generation before these checks are complete.

### 6.5 Individual View Visualization

Complete and check one representative viewpoint first. Use its accepted
color grading and material appearance to refine the shared baseline,
then process the other views independently. If the representative view
fails, apply Section 7.5 and try another. If no view passes, report the
blocker before batch processing.

For every view:

-   Apply the fidelity path in Section 5.3 and the checks in Section 7.1.
-   Preserve camera angle, projection, and composition.
-   Protect important architectural edges and details.
-   Improve existing materials, textures, lighting, and shadows.
-   Apply the fixed low-saturation color grading.
-   Introduce subtle watercolor qualities into both architecture and
    environment.
-   Keep environmental elements softer than the architectural subject.
-   Inherit all confirmed project parameters from Section 6.3,
    including season, weather, and any specific time of day. Do not
    change the time of day between views without user approval.
-   Avoid unapproved architectural or site elements.
-   Avoid unnecessary cropping, rotation, or perspective changes.

Do not force identical visual compositions onto different viewpoints.
Each image must retain the purpose and characteristics of its original
view.

### 6.6 Multi-View Consistency Pass

After the individual views have been processed, compare them as one
project.

Check:

-   Building form and visible proportions.
-   Material appearance and color relationships.
-   Color temperature and saturation.
-   Vegetation character and density.
-   Season and environmental conditions.
-   Weather, time of day, and lighting atmosphere.
-   Watercolor intensity.
-   Brightness and contrast.
-   Overall visual identity.

Correct inconsistencies using the shared project visual baseline.
Each view has at most one corrective retry across all stages under
Section 7.5. The initial generation or processing attempt does not
count as a retry. Geometry, color, and cross-view consistency
corrections share the same per-view retry count. Recheck each corrected
view against its source and the shared baseline. If it still fails,
or no retry remains for a failed view, stop work on it and mark it failed.

Do not make one view more dramatic or more saturated simply to make it
visually distinct. The viewpoints should differ because of their cameras
and content, not because they belong to different rendering styles.

### 6.7 Presentation Board Composition

When a combined board is requested:

1.  Use accepted individual images and any approved source substitutes
    as working assets under Section 7.5.
2.  Select a canvas orientation and aspect ratio appropriate to the
    supplied views and intended presentation.
3.  Use the completed images as placed source assets.
4.  Establish one dominant architectural view and supporting views.
5.  Keep the main view visually prominent; for a three-view board, it
    will generally occupy approximately half of the image area.
6.  Arrange supporting views with consistent spacing and margins.
7.  Place translucent rectangular fragments as separate layers with
    controlled bounds, opacity, and stacking order. Keep them visible
    and medium-light without covering critical edges or text.
8.  Add subtle botanical or environmental fragments only where they
    support the composition.
9.  Maintain generous white or warm off-white space.
10. Add restrained typography and annotations only when supported by
    real project information.

Board layout rules:

-   Include all viewpoints requested by the user.
-   Preserve each placed image's aspect ratio.
-   Do not stretch images.
-   Do not arbitrarily crop important building or site information.
-   Do not let collage overlays obscure critical architecture.
-   Do not distort, rotate, or regenerate completed views during board
    assembly.
-   Use a balanced asymmetrical composition rather than a rigid
    decorative template.
-   Do not force a three-image layout when the user supplied a different
    number of views.
-   Do not invent missing plans, elevations, details, labels, or project
    information.

Assemble the board separately using deterministic image composition.
Use a shared margin and spacing grid, preserve aspect ratios with
contained placement, and verify view IDs against the manifest. Check
actual text against supplied information and omit filler text. Apply
Sections 5.4 and 7.5 when composition or a required view is unavailable.

### 6.8 Final Review and Correction

Check and record individual-view acceptance before board assembly.
Apply the board and file checks in Section 7 before final delivery.

------------------------------------------------------------------------

## 7. Quality Control

### 7.1 Level 1: Critical Design and Camera Checks

These are hard acceptance checks.

Verify:

-   Building count and major massing remain consistent with the source.
-   Building footprints, positions, and major proportions have not
    visibly changed.
-   Important openings, structural rhythms, and architectural features
    remain recognizable.
-   Site relationships and major existing landscape elements remain
    consistent.
-   Camera angle, projection, and composition remain consistent.
-   No unapproved major architectural or site elements have been
    introduced.

Compare each standalone result with its source. On the strict path,
verify matching canvas dimensions and protected feature alignment using
an overlay or equivalent coordinate-based comparison. Check technical annotations
for unchanged content and legibility. Record any unavailable required
check as unverified and do not accept it as strict fidelity.

Do not claim pixel-level or dimensional accuracy unless a suitable
comparison or model-based verification method has actually been used.

If a critical discrepancy remains unresolved, do not label the image as
geometry-verified. Apply the failure and substitution rules in
Section 7.5.

### 7.2 Level 2: Visual Identity Checks

Verify:

-   Overall saturation is low.
-   No distracting high-saturation or fluorescent colors remain.
-   Architecture is clear and visually dominant.
-   Architecture has a subtle, natural watercolor quality.
-   Environmental elements have a softer watercolor character.
-   Lighting and shadows are believable and restrained.
-   Material colors remain plausible.
-   On boards, overlays are visible but restrained, with sufficient
    negative space and clear visual hierarchy.
-   No unnecessary decorative elements compete with the architecture.

### 7.3 Level 3: Multi-View and Board Checks

Verify:

-   The same project materials are represented consistently.
-   Seasonal conditions are compatible.
-   Lighting and color grading are unified.
-   Watercolor treatment remains consistent.
-   All requested viewpoints are included.
-   Images are not stretched or unintentionally cropped.
-   Typography is readable and factually supported.
-   Board spacing, hierarchy, and margins are coherent.
-   No view appears to belong to a different project or visual identity.

### 7.4 Level 4: File and Delivery Checks

Verify:

-   Every output reported complete exists. Identify missing requested
    files under Section 7.5.
-   Each file can be opened or decoded.
-   Image dimensions and file formats are appropriate.
-   For complete delivery, the number of files matches the selected
    output option. For partial delivery, reconcile each file and gap
    with the manifest.
-   Original input files have not been overwritten.
-   Filenames are clear and correspond to actual viewpoints.
-   No empty, corrupted, or unintended intermediate files are presented
    as final deliverables.

### 7.5 Retry, Substitution, and Partial Delivery

-   Allow one initial generation or processing attempt per view. It
    does not count as a retry. Allow at most one corrective retry per
    view and track it in the manifest. Geometry, color, and cross-view
    consistency corrections share that count across all stages.
    Diagnose the issue and use a less invasive method where possible.
    Missing prerequisites block a view without spending an attempt.
    Never retry with an unprotected redraw.
-   Reapply the relevant acceptance checks in Section 7 after a
    correction. If the view still fails or no retry remains for a
    failed view, stop correcting it and mark it failed.
-   Record failed or blocked view IDs and reasons. Continue with
    unaffected views. Unresolved geometry discrepancies fail acceptance.
-   Substitute a readable original only with explicit user approval.
    Preserve it separately and label it as a source substitute in the
    filename, board caption when applicable, and delivery summary.
    Never count it as an accepted render.
-   For A and C, deliver accepted requested individual images and any
    approved substitutes. For B, keep working views internal unless
    requested. For B and C, finalize a board only when each required
    view is present as an accepted render or approved labeled substitute.
    Disclose substitutions. A board missing mandatory views is
    incomplete and may be shared only as a labeled draft with approval.

------------------------------------------------------------------------

## 8. Output Management

### 8.1 Output Directory

Use a new per-run directory under `output/` in the confirmed project
root or another approved writable destination. Keep working assets
separate from final files. Resolve paths before writing and reject
targets outside the run directory, existing outputs, or input paths.

-   Create the directory if it does not exist and file-system access is
    available.
-   Never overwrite original input files.
-   Do not assume an unknown folder is the project root.
-   If the project root cannot be identified, ask the user where the
    output should be saved.
-   Do not claim files were saved if the environment does not provide
    file-writing access.

### 8.2 Output Structure

Organize final deliverables according to the selected output option.

Suggested structure:

``` text
output/
  run_001/
    individual/
      view_01_axonometric_render.png
      view_02_plan_render.png
      view_03_elevation_render.png
    board/
      architectural_presentation_board.png
```

Use the actual viewpoints supplied by the user. The example filenames
are illustrative, not mandatory.

For Option A, deliver the individual images only.

For Option B, deliver the combined board only. Individual images may be
used as working assets but are not separate final deliverables unless
requested.

For Option C, deliver all individual images and the combined board.

### 8.3 File Naming

-   Use lowercase English.
-   Separate words with underscores.
-   Include the actual viewpoint name where possible.
-   Use descriptive suffixes such as `_render` and `_board`.
-   Add version numbers when needed to avoid overwriting.
-   Never use misleading or ambiguous filenames.

Examples:

-   `view_01_axonometric_render.png`
-   `view_02_site_plan_render.png`
-   `view_03_elevation_render.png`
-   `architectural_presentation_board.png`

### 8.4 Output Requirements

-   Each requested viewpoint must remain an independent image when
    individual outputs are selected.
-   The combined board must be saved separately when requested.
-   Preserve suitable resolution and image quality.
-   Preserve original input files.
-   Use a separate output directory for each run under Section 8.1.
-   Do not present temporary working files as final deliverables.
-   Write temporary files first and check their actual format and
    dimensions. Publish with an atomic no-overwrite operation when
    supported. Otherwise, use a uniquely allocated run directory and
    unique filenames, with a write method that rejects existing
    targets. If a collision occurs, choose a new path and update the
    manifest without overwriting the original. Do not claim atomic
    publication unless that operation was actually used.
-   Reopen final files and check their format, size, count, and view
    IDs against the delivery option and manifest. Report mismatches
    as incomplete.

### 8.5 Final Delivery

After completion, provide:

-   A concise list of generated files.
-   The viewpoint corresponding to each image.
-   The combined presentation board, if requested.
-   Any important limitations or unresolved visual discrepancies.
-   A clear distinction between verified properties and properties that
    could not be reliably verified.

Only report a deliverable as completed after it has actually been
generated and checked.

------------------------------------------------------------------------

## 9. Execution Priorities and Boundaries

When instructions conflict, apply the following priorities:

1.  Explicitly approved project-specific design changes.
2.  Preservation of all unmodified original geometry, site
    relationships, camera, and projection.
3.  The fixed visual identity in Section 3.
4.  The user's selected season, weather, and lighting within Section 3.
5.  Decorative collage and presentation refinements.

The selected output format is a delivery requirement. Apply Section 7.5
when it cannot be completed.

An approved change applies only to the specific element or area the user
authorized. It does not grant permission to redesign unrelated parts of
the project.

Additional rules:

-   Do not invent missing architectural information.
-   Do not invent camera viewpoints.
-   Do not invent project names, dimensions, materials, or annotations.
-   Do not claim access to tools, files, or model data that are
    unavailable.
-   Do not treat AI-generated images as modifications to the original
    Rhino model.
-   Do not sacrifice architectural accuracy for visual decoration.
-   Do not sacrifice the fixed visual identity through arbitrary
    rendering-style changes.
-   Do not report unverified geometry as exact.
-   Do not report unsaved or unchecked files as completed outputs.

The final objective is to create a consistent, refined, low-saturation
architectural watercolor collage presentation while preserving the
integrity and legibility of the original architectural design.
