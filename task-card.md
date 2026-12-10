# view-to-render 任务定义卡

| 字段 | 课程演示定义 |
| --- | --- |
| Goal | 用已有 Rhino 视图生成同机位的材质表现 PNG，首先演示城市立面单面饰面。 |
| Trigger | 用户给出源视图和目标材质并请求固定机位渲染。指定使用当前 Rhino 视口时通过 MCP 获取画面。 |
| Exclusions | 从零构思空间、改 3D 模型、结构计算，以及凭空补视角。 |
| Inputs | 必需为可读源图或明确指定的 Rhino 视口，以及明确的增强或替换要求。替换时须指定目标材质。无法从图和描述唯一识别目标表面时，需要用户指出。可选为材质参考图、遮罩和输出位置。 |
| Tools | Codex 执行 Skill。Rhino MCP 获取视口图与相机信息。当前可用且已验证的图像编辑工具生成候选，Pillow 用于保形合成和文件验证。 |
| Fixed | 固定投影、画框和画面尺寸。保持建筑轮廓及轮廓线、楼层线、开口、地面线和相邻体块关系。 |
| Variable | 目标面的颜色、肌理与光泽。光照变化以用户指定范围为准。 |
| Outputs | 实际生成且通过检查的新 PNG，默认写入 `output/view-to-render/`。同时交付工具记录和验收结果。 |
| Acceptance | PNG 能解码，原图未覆盖，材质可辨，画框与固定构件对得上，遮罩外像素一致。 |
| Failure | 报出缺少的源图、材质或实际工具错误。候选未通过验收时停止交付。 |

[立面几何参考](examples/input/urban_elevation_input.png) · [轴测参考](examples/input/urban_axonometric_input.png) · [平面参考](examples/input/urban_plan_input.png)
