# View to Render

Version 2.1 · revised review candidate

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

Use the same workflow for completed buildings, partially completed
buildings, rough white models, and massing models. Design references may
accompany any of these inputs. Assess the visible level of completion
under Section 6.1.1. Optional Architectural Enhancement is off by
default and follows Sections 2.6 and 4.6.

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

Within Optional Architectural Enhancement, approved additions are limited
to their recorded locations and projected edit regions. Preserve all
existing detail and the original building envelope, height, floor count,
placement, spacing, footprints, and primary proportions. An enhancement
approval applies to the named details inside these limits.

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

### 2.6 Optional Architectural Enhancement

Track three separate permissions throughout the run.

| Permission | Scope |
|------------|-------|
| A. Original-design preservation | The default. Preserve the supplied architecture and site. Apply the existing strict-fidelity visual treatment to their original forms and details, including the baseline watercolor treatment of the existing environment. |
| B. Approved architectural detail enhancement | Add only the details, quantities or placement rules, faces or roof areas, and building IDs that the user approves in the shared design record. The module is off until the user enables it. |
| C. Environmental presentation enhancement | Apply optional environmental presentation changes within their separately approved scope under Sections 2.3 and 5.3. |

All three switch types default to **OFF**.

| Switch | Controls | Requirement to apply an enhancement |
|--------|----------|-------------------------------------|
| Master Switch | The Optional Architectural Enhancement module only. OFF stops all optional architectural detail enhancements. | ON permits planning and is required for architectural detail work. The user must also enable the relevant category and approve its scope. |
| Architectural Detail Switch | Each listed category independently, including balconies, windows, railings, roofs and parapets, and AC equipment locations. | ON for the specific category, Master Switch ON, and explicit approval of the specific details in the current design record. |
| Environmental Enhancement Switch | Optional environmental presentation only. | ON and explicit approval of the relevant environment scope. The Master Switch and Architectural Detail Switch have no effect on this permission. |

Enabling any switch does not substitute for a scope approval or another
switch. Turning either architectural switch off leaves independently
enabled and approved environmental work active. Turning the
Environmental Enhancement Switch off leaves independently enabled
and approved architectural work active. Turning off a switch does not
revoke recorded approvals for another scope. Original-design preservation
and its baseline visual treatment are always available. Apply this module
to the supplied view deliverables. Model editing requires a separate
request.

| Category | Eligible scope when approved |
|----------|------------------------------|
| Balconies | Defined location and arrangement inside the original building envelope. Default to recessed details or a treatment that preserves the original silhouettes in all supplied views. |
| Windows | Defined openings or window details on identified faces and existing levels. Preserve existing openings, floor lines, and structure. |
| Railings | Defined railing detail on the named edge or balcony. |
| Roofs and parapets | Defined roof-surface or parapet details within the existing roof form, height, and protected skyline. |
| Air-conditioning equipment locations | Defined AC equipment locations or supports at approved positions within the existing envelope. |
| Other ordinary ancillary details | An individually named feature and defined placement. Broad approval of this category requires a list of the included features. |

The optional detail path preserves the original building height, floor
count, position, and primary proportions. It allows balcony detail only
inside the original envelope with the original silhouette intact.
An exterior-projecting balcony changes the envelope. If the user asks
for one, treat it as a separately scoped design change, obtain separate
explicit authorization for the volume and its placement, and apply the
separate design-change rules in Section 9. Keep it outside the ordinary
detail enhancement workflow. Its approval leaves the original building
height, floor count, position, primary proportions, and source camera
constraints in force.

A balcony approval does not cover railings or AC equipment positions.
A single user approval can cover multiple items when each item and its
placement rule is listed in the approved record. Treat unlisted items
as disabled and keep existing details in all categories. If a category
is switched off, omit its additions consistently across affected views
and keep other approvals in effect within their recorded scope.

Mark ambiguous design content `UNCERTAIN`. Resolve the ambiguity with
source evidence or an explicit user design decision before including it
in the approved scope. Mark a view-level detail `UNVERIFIED` when the
available views do not support verifying its visibility, location, or
relationship to other geometry. Design approval and per-view
verification are separate. Keep both statuses in the design record and
disclose unresolved items in delivery. Apply the view-level handling in
Sections 6.3.1 and 7.5.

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

### 3.8 Optional Architectural Type and Macao Project Direction

Ordinary modern urban residential architecture is one optional type.
Use the supplied architectural type and design references for other
projects. When a building type is unclear, retain the source character
and leave the type unspecified. The architectural type governs design
language within an approved detail scope. Section 3.1 governs the
watercolor treatment across project types.

For the current Macao project, use ordinary modern urban apartment
buildings as the project direction. Retain simple flat roofs where
present. Where the approved scope calls for additions, use a moderate,
regular distribution of recessed or silhouette-preserving balconies
inside the original building envelope, regularly spaced ordinary residential
windows, simple railings, and a limited number of orderly AC equipment
locations. Use off-white, light gray, and soft warm gray while preserving
the material character supported by the source. Keep ornament simple
and forms restrained. Apply the project direction only to the applicable
Macao buildings and approved details. Preserve existing roof forms,
envelopes, heights, floor counts, positions, primary proportions, and
architectural details. An exterior-projecting balcony requires the
separate design-change approval in Sections 2.6 and 9.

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

The board must include the actual supplied viewpoints selected for the
task. Do not assume that the user has supplied exactly three views.
If the user has already stated the desired output format, do not ask
again.

-   If only one viewpoint is supplied, default to one individual
    visualization unless the user explicitly requests a board.
-   If two or more viewpoints are supplied and the desired output
    arrangement is unknown, ask the user to choose among these options.

#### A. Individual Images

-   Deliver each supplied viewpoint as a separate visualization.
-   Do not create a combined board.

#### B. Combined Presentation Board

-   Deliver one combined board containing the supplied viewpoints.
-   Individual images may be created as internal working materials.
    Deliver them separately only when requested.

#### C. Individual Images + Presentation Board

-   Deliver every supplied viewpoint as a separate visualization.
-   Also deliver one unified presentation board containing those views.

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

### 4.6 Architectural Enhancement Consultation and Approval

Inherit answers already provided about building intent, approved
references, switch choices, output, season, weather, and time. Record
the Master Switch, the Architectural Detail Switch for each category,
and the Environmental Enhancement Switch separately under Section 2.6.
Use OFF for switch states without an applicable user decision.
If a requested enhancement scope is missing, ask one consolidated scope
question covering only the missing architectural or environmental
scope. Offer relevant component categories for architectural work.
Include the question in the consultation limit in Section 4.1. Use an
explicit request to enable the Master Switch as permission to prepare
the architectural proposal. Establish separate user approvals for
the architectural and environmental scopes when both are requested.
Completion class or a supplied reference alone grants no permission to
add details.

Present the proposed shared design record from Section 6.3.1 for approval
as a single concise package. Identify building IDs, enabled categories,
what appears where, the reference basis, what stays fixed, and any
`UNCERTAIN` or `UNVERIFIED` items that affect the scope. Obtain approval
before an enhanced representative test or any enhanced delivery. Reuse
an existing explicit approval when it covers the same record and scope.
For a changed category, location, arrangement, or design rule, get
approval for the change. Preserve the approved parts that remain valid.

If a switch is off or approval or required evidence is pending, leave
the affected scope inactive, pending, or blocked as appropriate.
Continue the authorized original-design treatment and any independently
enabled, approved, and feasible work. When the user has requested only
an enhanced test, wait for the relevant approval or follow the fallback
in Section 7.5 if a prerequisite cannot be met. Keep the original output
and scene-setting consultation rules in Sections 4.2–4.5.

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

The Optional Architectural Enhancement scope in Section 2.6 is a
separate approval from presentation enhancement. Apply the strict
fidelity checks to approved details as well as to original-design
results. Check the approved placement in each source view before
editing. Use the source pixel grid to define the approved edit area and
the immutable protection area. Include silhouettes, existing openings
and detail, roof edges, structural lines, site boundaries, and technical
annotations in protection. Keep the approved edit area disjoint from it.
When a safe projected edit area cannot be established, leave that
detail unrendered in the affected view and apply Sections 6.3.1 and 7.5.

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

### 5.6 Protection for Approved Architectural Details

Before using the module, verify that the available tools can render or
composite the approved detail on the original grid, enforce the approved
edit area, and compare the result with both the source and the design
record. Check mask dimensions, orientation, alignment, and coverage on the
actual viewport. Include anti-aliased edge pixels, ambiguous junctions,
and foreground occluders in immutable protection. Use inward-only
feathering inside the approved edit area. Keep every editing weight in
protected pixels at zero.

When a tool can affect the protected pixels, composite the candidate
into the approved region on the original grid and deterministically
reinsert the exact source pixels in immutable protection before saving.
Check the enhancement pass for zero differences outside its approved edit area
against the corresponding pre-pass image. Before encoding, compare
the protected pixels with the source and retain the checked pre-encode
pixels until final verification. A separate visual treatment follows its
own scope and must pass the same final protection checks. Prompts and
reference images alone give no enforceable protection.

For any output that requires exact pixel protection, prefer PNG or TIFF
with a lossless encoding. Save the intended final file, reopen it, and
fully decode it. Verify its format, dimensions, orientation, channel
layout, and sample precision on the source grid. Compare its decoded
protected samples with the corresponding source samples, including
alpha when protected. Compare stored sample values before any
display-oriented conversion that would change those values.

Record the editing-stage and final-file comparison results separately.
If the final check differs, compare the reopened protected samples
with the pre-encode samples to distinguish encoding, export, or
decoding changes from editing changes. JPEG and other lossy encodings
cannot serve as evidence of exact pixel equality. If the final lossless
file cannot be decoded and reliably compared, mark final pixel protection
`UNVERIFIED` and withhold any claim of exact equality. Apply the
failure and retry rules in Section 7.5.

Prefer a deterministic localized method when it can represent the
approved design. Use strict, localized rendering or compositing for
plans, elevations, sections, and annotated views. Keep source technical
lines, annotations, and grids immutable. If no verified method can
meet these limits, block the enhancement and apply Section 7.5.

### 5.7 Skill Execution Identity

Record how the skill was executed before reporting work. Track the
execution identity and the rendering or delivery status as separate
fields. Use the run manifest or report to record the source path,
known revision, and available discovery or loading evidence.

-   Report native discovery only when the native Skill catalog or
    registry identifies the skill and its source.
-   Report a native invocation or successful native loading only when
    the runtime supplies evidence of that native action. A discovery
    entry alone establishes discovery.
-   When the user supplies the skill text or asks for it to be read
    manually, label this route **MANUAL SKILL EXECUTION** and
    **NOT NATIVE SKILL INVOCATION**. Describe a manual Markdown read as
    a manual read, even when it reads the same file that a native
    invocation would use.
-   If native discovery or loading cannot be verified, record the
    corresponding status as `UNVERIFIED`. If the available native
    catalog has no matching entry, report it as not discovered in
    that catalog.
-   Report rendering and delivery separately using the actual task
    state in Section 6.2. When only planning, inspection, or
    documentation was requested, record rendering as not run.

------------------------------------------------------------------------

## 6. Workflow

Follow this sequence when preparing the requested views.

1.  Inspect the inputs and classify visible architectural completion.
2.  Inventory identifiable architectural components and protected features.
3.  Confirm whether architectural enhancement is wanted and inherit known preferences.
4.  Prepare the shared architectural design record if enhancement is requested.
5.  Obtain the user's approval for the proposed details and record its scope.
6.  Process and check one representative view.
7.  Apply the architectural and environmental visual treatment within each approved scope.
8.  Check cross-view design consistency and visual consistency.
9.  Verify files and reconcile delivery against the selected output option.

On the default original-design path, skip the proposal and approval
steps for architectural additions. Keep the original consultation,
per-view quality checks, and output requirements.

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

#### 6.1.1 Architectural Completion

Assess completion from the supplied views and any verified design
references. Classify individual buildings when their completion varies.

| Completion class | Observable evidence | Default handling |
|------------------|---------------------|------------------|
| Completed architectural model | The supplied evidence describes the intended form, openings, and principal details. | Preserve existing detail and apply the original-design visual treatment. |
| Partially completed architectural model | Some faces or components are developed and others lack detail or supporting evidence. | Preserve developed parts. Consider only named gaps with user intent, evidence, and approval. |
| Rough white model | Primary form is visible with limited articulation in the supplied evidence. | Preserve what is present. Scope possible detail enhancement only when the user wants it. |
| Massing model | The input primarily describes placement, envelope, and relationships between volumes. | Preserve the massing. Use approved, evidence-backed detail proposals within the envelope when requested. |

White or gray materials alone do not establish completion or enhancement
need. A white model can already encode a resolved design, and low detail
can be the intended presentation. Record the observed evidence and mark
the classification `UNCERTAIN` when the available views cannot support
one. A design reference is an evidence source for any class, with scope
limited to the elements and building identity it supports.

#### 6.1.2 Architectural Component Inventory

For each building ID and supplied view, record existing, proposed, and
`UNCERTAIN` components, including the six categories in Section 2.6.
Identify existing floor references, roof form, openings, structural lines,
and silhouette segments that require protection. Record which face or
roof area each component belongs to, its sightline or occlusion where
visible, and the source view or reference that supports it. Preserve
existing features in every category, including ones that are disabled for
new additions.

### 6.2 Viewpoint Manifest

Record one row per requested viewport, including expected views whose
source is missing: source file, stable view ID, viewpoint type, Rhino
reference if available, processing method, attempt count, status,
output path, and acceptance result with reasons.

Use statuses pending, processing, accepted, failed, blocked, or source
substitute. Use the corresponding export as the camera authority.
Reconcile delivery against this manifest.

For an enhancement request, record the shared design revision and
approval, per-view masks and verification status, and any fallback
treatment used by that view. Keep the same per-view attempt and
corrective retry count across the visual and enhancement stages.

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

#### 6.3.1 Shared Architectural Design Record

Before approval, create one project-wide, versioned record for all
affected views. Reference the source exports, available design references,
stable building IDs, and the completion and component inventory. Keep
recorded placements tied to the same faces, existing levels and roof
areas. Reuse the record across axonometric, elevation, plan, section,
and other supplied views.

For each proposed component or repeated group, record the category,
building and face or roof area, feature ID, reference basis, existing
level or spatial anchor, placement and repetition rules, and any
available approved dimensions. Record the architectural and environmental
switch states separately under Section 2.6, the scope and source of the
user's approval for each, the record revision, and any
`UNCERTAIN` design decisions. Leave unsupported dimensions unset and
render only details whose required constraints can be verified. Record
the existing roof form, floor count, and protected envelope as shared
constraints where the source supports them. Mark unverified constraints
and withhold any detail that relies on them. For example, withhold
repeated windows when the existing levels needed for spacing are
unverified. Preserve the supplied form and visible floor lines.

For each view, map the same approved IDs to their expected appearance,
document the visibility and occlusion evidence, and record approved edit
and immutable protection regions on the identified source grid. Record
the source dimensions, projection, and mask alignment checks.
Existing drawings and views establish actual relationships. Approved
design references or user decisions can supply design intent for
proposed details. When the available views
cannot verify a detail's extent, alignment, or spatial relationship,
mark the detail `UNVERIFIED` for that view. Omit the unsupported
depiction, keep its source pixels, and record the reason. Document
demonstrable occlusion or exclusion from the frame so the detail is not
drawn through an occluder or beyond the source framing. If omission
would make visible views disagree, block that detail as a group and
apply Section 7.5.

Treat approval as applying to the recorded revision. Once approved,
use the representative view as a test of the shared record. A successful
test is a visual reference for the other views under Section 6.3,
with unchanged source camera and geometry authority.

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

For architectural additions, finish the component inventory, confirm
the applicable category switches, and obtain approval for the shared
record under Section 4.6. Verify tool capability, exact per-view
alignment and protection, and consistency of the planned projection
before treating any view. Resolve an unsupported detail through the
original-design fallback in Section 7.5 when it cannot be verified.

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

For an approved enhancement, start with the view that shows the
proposed details and their protected context most clearly. Check each
result against the approved positions and rules as well as the original
source. Keep architecture and environment within their respective scope.
When a representative enhancement fails, apply Section 7.5 before
continuing with any dependent view.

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

For approved architectural details, compare the results against the same
recorded revision and stable building and feature IDs. Verify balcony
location and repetition, existing floor count and level alignment, roof
form, window placement and rhythm, railings, and visible AC assignments
where applicable. Respect view-specific occlusion. Never infer
unsupported spatial relationships to make the views appear consistent.
Record evidence gaps and resolve affected details as a group under
Sections 6.3.1 and 7.5.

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

For exact pixel protection, record the source and protected region and
check the decoded samples of the saved, final lossless file under
Section 5.6. Require zero changed protected pixels across all protected
channels. Report editing-stage protection and final-file protection
separately. Treat a lossy export or a missing final comparison as
`UNVERIFIED` for exact equality. An overlay or a successful in-memory
check alone does not establish equality in the final file.

If a critical discrepancy remains unresolved, do not label the image as
geometry-verified. Apply the failure and substitution rules in
Section 7.5.

When Optional Architectural Enhancement is used, compare the result with
the original source and the approved revision. Verify that the immutable
protection pixels match the source exactly, the enhancement pass changes
only permitted coordinates, and the allowed additions match their
approved category, face or roof area, placement, and repetition. Verify
the original floor count, building heights, envelopes and spacing,
silhouettes, source composition, and still-visible existing details.
Record any required check that cannot be performed as `UNVERIFIED`.
Protected pixel equality establishes fidelity in the checked pixels.
Verify the additions separately against the design record.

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

For enhanced assets, confirm one shared revision across the approved
depictions. Check common floor and roof references, approved component
IDs and arrangement, and the projected appearance in each view. Inspect
occlusion and any `UNVERIFIED` feature records. Apply Section 7.5 before
accepting an unresolved contradiction or assembling a board with it.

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

#### Architectural Enhancement Failure or Fallback

Use the safe original-design path when the approved addition cannot be
verified or the required protection is unavailable. An unmet
prerequisite blocks the affected detail before processing and consumes
no attempt. For a view with no attempt yet, use its initial attempt on
safe original-design treatment when that treatment is in scope. If
enhancement has already been attempted, use an existing verified
original-design result when it meets the current scope, or use the
remaining corrective retry for a controlled original-design result
when available. If there is no retry and no suitable verified result,
mark the affected view failed or incomplete and stop correcting it.
Apply the same per-view budget to representative tests, consistency
corrections, and fallback. Revising the design record does not reset
that budget. Use protected methods throughout.

Keep the same fallback design for all affected views. When a required
depiction is `UNVERIFIED` or would show a contradictory feature, omit
that detail consistently and preserve the source design in affected
views. Keep the selected file arrangement. Record omitted additions,
protected source appearance, and any incomplete enhancement in the
manifest and delivery summary. If the user required the omitted
enhancement, disclose the incomplete scope and obtain approval before
publishing an unenhanced partial deliverable. The readable original
substitute still requires its own explicit approval and labeling.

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
-   For exact pixel protection, prefer lossless PNG or TIFF. Reopen and
    fully decode the final file, compare its protected samples with the
    source under Sections 5.6 and 7.1, and record the encoding, the
    comparison region, and the final result separately from the
    editing-stage check. A JPEG or other lossy copy may serve as a
    preview. Use the verified lossless file for exact-pixel acceptance.
    If the exact final comparison cannot be made, report it as
    `UNVERIFIED`.

-   For an enhancement run, keep the approved shared design revision,
    protection and edit checks, and per-view status with the working
    records for the run. Keep the user's selected deliverable structure
    and record which final files correspond to that revision or its
    original-design fallback.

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

For optional architectural enhancement, summarize the applied approved
categories, any `UNCERTAIN` or `UNVERIFIED` items left out, and any
original-design fallback or incomplete scope. Apply the substitute and
board delivery rules in Section 7.5.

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

The original preservation path remains the default. Apply Section 2.6:
all switches default to OFF. Architectural detail work requires the
Master Switch, the enabled Architectural Detail Switch category, and
approval of that scope. Environmental presentation enhancement requires
its own Environmental Enhancement Switch and approved scope. Switching
either scope off leaves the other independently enabled and approved
scope active. The switches do not substitute for approval.

Within the optional architectural module, preserve the source envelope
and the other invariant geometry and protection requirements. Source
images govern camera, projection, and framing for all paths. Scope an
exterior-projecting balcony as a separate design change and obtain
explicit approval for that volume and placement before executing it.
Retain the original height, floor count, building position, primary
proportions, and camera constraints. A separately requested model edit
or redesign remains subject to the original scope rules.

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
