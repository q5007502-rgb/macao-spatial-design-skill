# 固定机位立面材质表达

`view-to-render` 是供建筑和景观设计学生使用的 Agent Skill。给出一张已有的 Rhino 视图及可编辑的表面，Codex 输出同画幅的增强或材料替换 PNG。课程样例采用 Path B，使用 Rhino 正投影立面比较灰白白模材质增强与低饱和陶土灰泥。

![T2 陶土灰泥](examples/output/urban_elevation_t2-muted-terracotta.png)

## 在 Codex 运行

在 Codex 打开仓库根目录后新建聊天，输入以下请求。

```text
使用 $view-to-render。
以 examples/input/urban_elevation_input.png 为源图。
依据 examples/requests/center-left-facade.json 限定要编辑的正立面。
保留灰白白模材质及原有的光影关系，增强细颗粒和哑光层次。
将结果另存为新 PNG，检查屋顶线、地面线、轮廓及遮罩外像素。
```

替换任务需指定目标材质。T2 使用验收后的 T1 图作为基线，沿用遮罩，只把该表面换为低饱和陶土灰泥。查看 [Skill 源码](.agents/skills/view-to-render/SKILL.md)、[任务定义](task-card.md) 和 [T1–T3 测试记录](tests/test-log.md)。

## 依赖与复测

- **新出图**需要在当前会话接入支持源图编辑的工具。候选图与源图对齐后，可用包内 Pillow 脚本按遮罩合成。工具未接入时可检查现有成品。
- **复核归档成品**需要 Python 3.11+ 和 Pillow。从仓库根目录运行以下命令。它记录文件哈希、尺寸及图片在遮罩外的像素差异。

```powershell
python tests/verify_outputs.py
```

- **从 Rhino 当前视口取图**需要运行 Rhino 8 与 Rhino MCP 插件。仓库样例底图可直接打开，复测样例无需安装 Rhino。见 [Rhino MCP 说明](.agents/skills/view-to-render/references/rhino-mcp.md)。

## 验收与范围

源图确定机位、投影、画幅和几何。遮罩外逐像素比对，遮罩内目视核查边界、接缝及材质。合成需要候选图与底图画幅对齐。实例证据为城市白模的固定立面，PNG 表现应回到模型核实几何和尺寸。

城市白模图来自本仓库现有 Rhino 导出样例。独立的 Rhino MCP 示例使用 Rhino 自带材质场景。课程格式参考 [Agent Skills 规范](https://agentskills.io/specification)，视口捕获参考 [McNeel Rhino MCP](https://mcneel.github.io/RhinoAI/docs/getting-started/codex/)。
