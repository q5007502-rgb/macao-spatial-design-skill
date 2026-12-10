# view-to-render 测试记录

2026 年 12 月 10 日 · Path B · Rhino 固定机位材质表达

| 测试 | 输入与预期 | 实际结果 |
| --- | --- | --- |
| T1 正常 | [Rhino 立面](../examples/input/urban_elevation_input.png)与[遮罩](../examples/requests/center-left-facade.json)。沿用灰白材质，增强指定面的纹理和哑光层次。 | [T1 归档成品](../examples/output/t1-original-finish.png)通过文件和范围验收。6770 × 2738，遮罩外变化 0 像素。 |
| T2 变化 | 沿用已验收的 T1 图及同一遮罩，将目标面替换为低饱和陶土灰泥。 | [T2 归档成品](../examples/output/urban_elevation_t2-muted-terracotta.png)通过文件和范围验收。尺寸相同，遮罩外变化 0 像素。 |
| T3 缺项 | 给出立面和目标区，要求替换材质，省略新材质。 | Codex 报告缺项，未出图。[实际回复节选](evidence/t3-codex.txt) |

## 复测

运行 `python tests/verify_outputs.py` 比对两张归档成品。T1 对照原始 Rhino 立面，T2 对照 T1。每次检查画幅、Alpha、遮罩内变化和遮罩外逐像素差异。实测结果见 [验收记录](evidence/verification.json)。

[T1](../examples/requests/t1.txt) 和 [T2](../examples/requests/t2.txt) 分别说明材质目标和保护范围。当前交付的 T1、T2 证据覆盖成品和像素验收。要核查生成过程，需使用当前接入的图像编辑工具重跑并保留完整调用记录。视口捕获是独立测试，见 [Rhino MCP 证据](evidence/rhino-mcp-capture.json)。

## 审图与修订

- 生成候选可能在连续白模面引入额外接缝。对齐到 Rhino 源图后按遮罩合成，比较屋顶线、地面线、墙面边界及遮罩内可见构件。
- T1 保留灰白色系。T2 的连续陶土表面边缘有窄的明暗过渡，可在汇报放大图复核。
- 替换任务把新材质检查放在生成前。增强任务可以沿用底图已有的材质外观。
