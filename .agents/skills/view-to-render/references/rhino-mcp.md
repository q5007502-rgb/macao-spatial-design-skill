# Rhino MCP 视口捕获

当任务指定使用当前 Rhino 视口时，使用实际活动文档的相机、投影和图像。已提供并指定为源的 Rhino 导出图可直接进入图像编辑。

1. 在 Rhino 8 安装 McNeel 的 `Rhino-MCP-Platform`，打开目标模型并激活指定视口。在 Rhino 执行 `MCPStart`，记录命令回显的本机端口。也可按 [McNeel 的 Codex 配置](https://mcneel.github.io/RhinoAI/docs/getting-started/codex/) 连接路由器。
2. 从当前 MCP 会话列出工具。用 `get_context` 核对活动视口、文档对象数、投影和相机。用 `get_viewport_image` 按目标视口的纵横比捕获图像。沿用现有相机字段和构图。核对截图元数据，捕获后再读一次 `get_context`。核对可见对象数、实际 JPEG 尺寸、相机和活动视口。
3. 只有本机 HTTP 端点时，用 `scripts/rhino_capture.py --endpoint http://localhost:10500/ --width 1080 --height 720 --output SOURCE.jpg` 实际调用上述链。替换端口与尺寸。只有用户明确指定显示模式或当前显示模式实际无法得到可用源图时，按任务要求加 `--display-mode`，保留两次查询及捕获返回的元数据。
4. 打开捕获图，确认模型内容和机位符合任务，再把该 JPG 交给图像编辑工具。连接失败、模型为空、捕获内容不符或相机发生变化时，报告实际问题，使用用户另行指定的导出源图时再继续。
