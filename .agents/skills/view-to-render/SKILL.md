---
name: view-to-render
description: >-
  根据已有 Rhino 视图或建筑、景观源图做固定机位材质渲染并交付新 PNG。
  用户提供源视图并要求增强原材质或替换指定材质，或明确要求从当前 Rhino 视口开始时使用。
  默认采用固定的清爽低饱和建筑景观水彩拼贴风格，支持按要求交付多视图图板。
  建模、空间重设计及文档审阅另行处理。
---

# View to Render

收到固定机位任务时执行下列三步。用户已给出源视图和材质目标，且可定位处理范围时，直接出图。只追问影响执行的缺项。明确请求水彩表现、建筑细节增强、图板或多视图统一表现时，读取 [表现与图板流程](references/presentation.md) 的相关分支。保留其中的构件审批、保护、组图与交付规则，视觉风格、素材来源和编辑范围以本文件为准。季节、天气和时段仅在获准调整环境且确实影响任务时询问，沿用对话与底图中已有的信息。

## 核对

1. 解码用户指定的 PNG 或 JPEG，记录源图路径及尺寸。仅当用户指定以当前 Rhino 视口为源时，依 [Rhino MCP 流程](references/rhino-mcp.md) 获取截图与相机证据。素材图只提供目标区域的色彩、纹理或光泽参考。
2. 确认任务是增强原材质还是替换指定材质，由已有指令确定，并定位目标表面和允许变化的光照。
   - **T1｜增强原材质。** 保留源图材质种类、分区和颜色关系，在获准范围内增强纹理、光影、反射与透明度。身份不明确的表面沿用可见外观。白模保留白模材质体系。
   - **T2｜替换指定材质。** 确认目标表面及替换材质。与 T1 成对比较时，以已验收的 T1 同机位 PNG 为编辑与对照基线。独立替换任务以指定源图为基线。仅替换指定面的材质表现，沿用基线的光影、其他材质、环境及现有拼贴。
   - 缺源视图、缺替换材质或无法唯一定位必需的目标表面时，指出具体缺项并暂停受影响的生成。T1 已明确要求整体增强时，按可见材质分区制定允许范围。
3. 在源图上记录目标边界及须对照的固定特征，如屋顶轮廓、开口、阴角、楼层线和场地边缘。默认沿用源图尺寸、视角、裁切和光影。针对待编辑面准备源图坐标的遮罩，保护开口和关键边线。有材质参考图时先读取并提取适用特征。
4. 核实本次环境可调用支持源图编辑的图像生成工具。选用当前已连接、支持使用实际源图的编辑工具。工具或权限不可用时，报告具体原因并停止出图。
5. 以原始 Rhino 模型和源图为几何依据。保留模型、相机位置、视角、投影、透视、构图、宽高比、比例和空间关系。门窗、立柱、屋顶、栏杆及场地元素按源图保护。建筑细节增强仅按另有明确批准的图像表现范围执行。保护规则与用户许可的编辑范围优先于艺术风格，风格本身不扩大遮罩。有多个视角时，先确认各视角共用的材质身份、颜色关系、光照条件和已获准的变化，再逐图按对应底图核验。

## 生成

1. 实际调用已核实的工具，传入编辑基线、目标材质和限定范围。将下文的英文固定 Prompt 作为风格指令，前置本轮的英文任务说明，写明 T1 保留或 T2 替换、目标表面、允许变化、须保护特征及交付类型。保留与本轮范围相符的要求。有独立负面提示词字段时，将 `Negative Prompt` 段放入该字段，否则随主提示词提交一次。使用工具支持的遮罩，按源图坐标把接受的局部结果合成回编辑基线。可用 [Pillow 合成脚本](scripts/render_material.py) 执行并核验遮罩外像素。生成候选尺寸或画框不匹配时，先核实能否准确对齐。
2. 使用用户指定的输出目录，默认 `output/view-to-render/`。用源图名、材质和版本区分 PNG。每次创建新文件，源图及已有文件均保留。候选稿留在工作目录中，直到通过检查。
3. 拼贴用可追溯的实际裁片独立合成，记录素材来源，用图层控制片段的尺寸、位置、透明度和叠放顺序。素材限于原始场景或用户提供的参考图，禁止用生成的片段冒充原场景。单张效果图的图像层限于已获准的环境编辑范围，保护源图画框。用户选择展板时，用已验收的同机位图像另行合成版面，采用暖白或纯白底、充足留白和不对称矩形叠层，以建筑为主要视觉焦点。细线、轻量文字和有依据的简洁标注用于展板。

## 检查

1. 重新打开实际 PNG，核实格式、尺寸、可读性和源图是否完好。局部编辑核算遮罩外的差异。将源图与结果以相同画框对照，逐项检查已记录的轮廓、开口、楼层线、接缝和相对位置，再确认材质特征和范围符合请求。
2. 发现漂移、遮罩越界或材质错误时，收紧范围或修正参数后重试一次。仍有关键偏差、调用失败或无法解码时，报告实际原因及未通过项，成品路径仅用于通过检查的 PNG。
3. 交付新 PNG 路径、实际工具、材质范围和检查结果。用到 Rhino MCP 时同时给出捕获路径、视口和投影证据。一个可读候选文件只有通过材质与固定关系检查，才算交付。
4. 在交付尺寸检查材质分区、轮廓清晰度和可辨细节。T1 逐一核对原材质种类和分区。T2 对照编辑基线验证指定面出现预期材质、遮罩外解码像素一致。多视角核对同类材质、色彩和光照表达。检查拼贴素材出处、矩形叠放和建筑关键部位的可读性。图板核对所放视图的宽高比和标注依据。

## 固定风格与英文图像提示词

默认风格为 **AIRY ARCHITECTURAL WATERCOLOR COLLAGE**。以下提示词定义固定的视觉与材质表现，终端使用者只决定项目输入、编辑范围和交付形式。固定风格按授权范围应用，未授权区域保持底图外观。

```text
Overall Aesthetic
Apply AIRY ARCHITECTURAL WATERCOLOR COLLAGE to the supplied architectural view within the authorized edit area. Create a fresh, bright, airy, low-saturation image with the refinement of an architectural competition portfolio. Keep the architecture crisp, legible and visually dominant, with realistic materials and a gently illustrated landscape. Retain the source composition, including open space where present. Preserve framing, aspect ratio, camera position, projection, perspective, proportions, spatial relationships, and protected building and site features. Follow the requested material operation and the edit mask. Keep the result natural, restrained and elegant.

Architectural Material Expression
Keep structural profiles, edges and material boundaries crisp. Preserve surface identity and zoning for an enhancement task. For a replacement task, apply the specified material only to the named surface. Render fine texture, shading, reflectance and transparency where the scope permits, matching the scale and visual character of the material. Apply these treatments to the relevant existing or authorized materials.
- Timber. Use natural pale timber and fine, legible grain with soft shading. Avoid orange-yellow, red-brown and saturated stains.
- Stone. Use pale gray, greige or warm gray natural stone with subtle mineral texture and restrained contrast.
- Concrete. Use pale gray, warm white or muted gray, with fine mineral grain and realistic tonal variation. Avoid smoothing away texture and plastic-looking sheen.
- Glass. Retain clarity, edge definition and subtle visible thickness. Use natural reflections of the supplied scene and restrained environmental reflections. Preserve the transparency appropriate to the glazing.
- Metal. Use muted gray or pale silver with soft reflections and controlled highlights.
- Water. Keep water clear and blue-gray or gray-green, with fine ripples and soft natural reflections from the scene.
- Planting. Use soft gray-green, pale olive and sage. Keep source plant silhouettes, natural layering and readable foliage. Use light transparent washes and restrained texture where appropriate.
- Ground and landscape surfaces. Use pale gray, off-white or natural muted earth tones with fine, believable texture and a light watercolor grain where suitable.

Landscape Watercolor Treatment
Use diluted washes, translucent color, soft transitions and delicate paper grain or pigment granulation primarily on existing trees, grasses, rocks, water and distant landscape. Retain their recognizable silhouettes, positions and spatial layering. Keep wash edges away from protected building contours, openings and annotations. Use restrained surface texture on architecture while keeping its lines and materials distinct.

Translucent Rectangular Collage
Use varied rectangular fragments with moderate opacity and clear, soft boundaries. Stagger them in an orderly asymmetrical arrangement. Use a controlled range of opacity, tone and texture to create depth, with the main architectural view remaining dominant. Use only actual crops from the source scene or user-provided reference images, such as foliage, tree shadows, water, stone, architectural close-ups and landscape textures. Keep the fragments visually distinct from the underlying design. In a standalone image, preserve the original framing and keep layers inside authorized environmental areas. In a requested board layout, place layers in open space around the completed views on a white or warm-white ground. Keep key architectural edges and landscape anchors legible. When layers are composited separately, render the supplied view without adding new layers. Retain existing layers during a material-only replacement.

Color Palette
Use Warm White, Ivory, Pale Gray, Greige, Muted Beige, Soft Sage Green, Pale Olive, Blue Gray, Natural Timber and Light Stone as the fixed color direction. Use low saturation and low to moderate contrast. Preserve the source material color relationships during enhancement and represent the specified replacement color with restrained chroma. Use a shared palette and material appearance across views of the same project.

Lighting
Where lighting changes are authorized, use bright, soft, naturally diffused light, with gentle shadows, controlled highlights and readable spatial depth. Show subtle planting shadows and plausible glass and water reflections where visible. Respect the provided season, weather and time of day within this lighting character. Preserve source lighting in areas outside the task scope and match the baseline lighting for material-only replacements.

Negative Prompt
No change to protected geometry, camera, perspective, crop, aspect ratio, proportions or site layout. No unapproved additions, removals, relocations or alterations of buildings, windows, doors, columns, roofs, railings or landscape elements. No unapproved material replacement or material bleeding across zone boundaries. No fluorescent or highly saturated colors, harsh warm-cool clashes, blown highlights, harsh direct sunlight, cinematic lighting, oversharpening, heavy oil-paint texture, coarse brushstrokes, excessive watercolor bleed or blurred architecture. No opaque blue mirror glazing, oversaturated mirror-like water, plastic finishes, oversized collage blocks, cluttered photo piles, fabricated source fragments or overlays hiding critical features. No added text, board layout or decorative borders in standalone images.
```
