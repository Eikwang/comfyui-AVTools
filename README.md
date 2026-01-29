# ComfyUI-AVTools

这个节点的功能来自于@princepainter开发的Painter系列。我将其进行了一些优化（依赖调整，参数汉化等），并将其整合为一个标准化项目。
此项目不会更新新功能，只会在使用中发现问题时修复。如果您需要及时保持更新，体验新功能，请安装@princepainter原版插件。
ComfyUI 高级视频生成工具集，将多个视频生成相关的 ComfyUI 扩展整合为一个标准化项目。

## 功能特性

### 🎨 视频生成
- **Painter 图生视频 (Wan2.2)**: 增强版图生视频，修复4步LoRA慢动作问题
- **Painter 高级图生视频**: 带防色偏功能的高级图生视频
- **Painter 音频驱动视频**: 音频驱动视频生成（InfiniteTalk），支持唇形同步
- **Painter LTX 视频生成**: LTX 视频 latent 生成，支持首尾帧控制
- **Painter LTX 视频增强版**: 支持缩放和首尾帧控制
- **Painter 长视频生成**: 多段视频连接生成
- **Painter 首尾帧视频**: 支持动态幅度调节

### 🖼️ 图像编辑
- **Painter Flux 图像编辑**: 支持最多3张参考图
- **Painter Qwen 图像编辑**: 支持最多8张参考图
- **Painter Qwen 图像编辑增强版**: 像素级精确控制

### 🎬 视频处理
- **Painter 视频合并**: 支持多种输出格式
- **Painter 多功能图生视频**: 支持分段生成
- **Painter 批次帧合并**: 批次帧合并工具
- **Painter 提示词列表**: 提示词列表生成工具

### ⚡ 采样器
- **Painter 双模型采样器**: 双模型串联采样器，支持高精度生成
- **Painter LTXV 采样器**: LTXV 专用采样器，支持音视频分离

### ℹ️ 工具
- **视频信息获取**: 获取视频源文件和加载后的信息

## 安装方法

### 方法一：通过 ComfyUI Manager 安装
1. 打开 ComfyUI Manager
2. 搜索 "comfyui-AVTools"
3. 点击安装

### 方法二：手动安装
1. 克隆或下载本项目
2. 将项目文件夹复制到 ComfyUI 的 `custom_nodes` 目录
3. 重启 ComfyUI

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/Eikwang/comfyui-AVTools.git
```

## 节点分类

### 视频生成 (Video Generation)
位于 `conditioning/video_models` 和 `latent/video/ltxv` 分类下

| 节点名称 | 功能描述 |
|---------|---------|
| PainterI2V | Wan2.2 图生视频（慢动作修复） |
| PainterI2VAdvanced | 高级图生视频（防色偏） |
| PainterAI2V | 音频驱动视频生成（InfiniteTalk） |
| PainterLTX2V | LTX 视频 latent 生成 |
| PainterLTX2VPlus | LTX 视频增强版（含缩放） |
| PainterLongVideo | 长视频生成 |
| PainterFLF2V | 首尾帧视频生成（动态增强） |

### 图像编辑 (Image Editing)
位于 `advanced/conditioning` 分类下

| 节点名称 | 功能描述 |
|---------|---------|
| PainterFluxImageEdit | Flux 图像编辑（支持3图） |
| PainterQwenImageEdit | Qwen 图像编辑（支持8图） |
| PainterQwenImageEditPlus | Qwen 图像编辑增强版（像素级） |

### 视频处理 (Video Processing)
位于 `Painter/Video` 和 `Painter/Wan` 分类下

| 节点名称 | 功能描述 |
|---------|---------|
| PainterVideoCombine | 视频合并与输出 |
| PainterMultiF2V | 多功能图生视频（分段生成） |
| PainterCombineFromBatch | 批次帧合并 |
| PainterPrompt | 提示词列表生成 |

### 采样器 (Samplers)
位于 `sampling/painter` 和 `sampling` 分类下

| 节点名称 | 功能描述 |
|---------|---------|
| PainterSampler | 双模型串联采样器 |
| PainterSamplerLTXV | LTXV 专用采样器 |

### 工具 (Utilities)
位于 `VideoInfo` 分类下

| 节点名称 | 功能描述 |
|---------|---------|
| VideoInfoSource | 视频源信息获取 |
| VideoInfoLoaded | 视频加载信息获取 |

## 使用示例

### 图生视频工作流
1. 使用 `PainterI2V` 节点将静态图像转换为视频
2. 连接到双模型采样器进行生成
3. 使用 `PainterVideoCombine` 节点输出最终视频

### 音频驱动视频工作流
1. 加载音频文件
2. 使用 `PainterAI2V` 节点生成唇形同步视频
3. 合并输出最终视频

## 依赖说明

- `torch>=2.0.0`
- `numpy>=1.24.0`
- `imageio-ffmpeg>=0.4.8` (用于视频处理)
- `soundfile>=0.12.1` (用于音频处理)
- `Pillow>=10.0.0`

## 版本历史

### v1.0.0 (2026-01-29)
- 初始版本
- 整合所有 Painter 系列节点
- 添加中文本地化支持

## 许可证

MIT License

## 贡献者

感谢所有为这个项目做出贡献的人！
