MANIFEST = {
    "name": "comfyui-AVTools",
    "version": "1.0.0",
    "author": "AVTools Community",
    "description": "ComfyUI 高级视频生成工具集，包含图生视频、音频驱动、视频编辑等多种功能",
    "tags": ["video", "i2v", "a2v", "ltx", "image-editing", "sampling"],
    "requirements": ["torch", "numpy", "imageio-ffmpeg", "soundfile"],
    "custom_nodes": {
        "PainterI2V": {
            "category": "conditioning/video_models",
            "display_name": "🎨 Painter 图生视频 (Wan2.2)",
            "description": "增强版图生视频节点，修复4步LoRA慢动作问题"
        },
        "PainterI2VAdvanced": {
            "category": "conditioning/video_models", 
            "display_name": "🎨 Painter 高级图生视频",
            "description": "高级图生视频节点，带防色偏功能"
        },
        "PainterAI2V": {
            "category": "conditioning/video_models",
            "display_name": "🎵 Painter 音频驱动视频",
            "description": "音频驱动视频生成（InfiniteTalk），支持唇形同步"
        },
        "PainterLTX2V": {
            "category": "latent/video/ltxv",
            "display_name": "🎬 Painter LTX 视频生成",
            "description": "LTX 视频 latent 生成，支持首尾帧控制"
        },
        "PainterLTX2VPlus": {
            "category": "latent/video/ltxv",
            "display_name": "🎬 Painter LTX 视频增强版",
            "description": "LTX 视频增强版，支持缩放和首尾帧控制"
        },
        "PainterLongVideo": {
            "category": "video/painter",
            "display_name": "🎞️ Painter 长视频生成",
            "description": "长视频生成节点，支持多段视频连接"
        },
        "PainterFLF2V": {
            "category": "conditioning/video_models",
            "display_name": "🎞️ Painter 首尾帧视频",
            "description": "首尾帧视频生成，支持动态幅度调节"
        },
        "PainterFluxImageEdit": {
            "category": "advanced/conditioning",
            "display_name": "🖼️ Painter Flux 图像编辑",
            "description": "Flux 图像编辑，支持最多3张参考图"
        },
        "PainterQwenImageEdit": {
            "category": "advanced/conditioning",
            "display_name": "🖼️ Painter Qwen 图像编辑",
            "description": "Qwen 图像编辑，支持最多8张参考图"
        },
        "PainterQwenImageEditPlus": {
            "category": "advanced/conditioning",
            "display_name": "🖼️ Painter Qwen 图像编辑增强版",
            "description": "Qwen 图像编辑增强版，像素级精确控制"
        },
        "PainterVideoCombine": {
            "category": "Painter/Video",
            "display_name": "🎬 Painter 视频合并",
            "description": "视频合并节点，支持多种输出格式"
        },
        "PainterMultiF2V": {
            "category": "Painter/Wan",
            "display_name": "🎞️ Painter 多功能图生视频",
            "description": "多功能图生视频，支持分段生成"
        },
        "PainterCombineFromBatch": {
            "category": "Painter/Wan",
            "display_name": "📦 Painter 批次帧合并",
            "description": "批次帧合并节点"
        },
        "PainterPrompt": {
            "category": "Painter/Wan",
            "display_name": "📝 Painter 提示词列表",
            "description": "提示词列表生成工具"
        },
        "PainterSampler": {
            "category": "sampling/painter",
            "display_name": "⚡ Painter 双模型采样器",
            "description": "双模型串联采样器，支持高精度生成"
        },
        "PainterSamplerLTXV": {
            "category": "sampling",
            "display_name": "⚡ Painter LTXV 采样器",
            "description": "LTXV 专用采样器，支持音视频分离"
        },
        "VideoInfoSource": {
            "category": "VideoInfo",
            "display_name": "ℹ️ 视频信息 (源)",
            "description": "获取视频源文件信息"
        },
        "VideoInfoLoaded": {
            "category": "VideoInfo",
            "display_name": "ℹ️ 视频信息 (加载)",
            "description": "获取已加载视频信息"
        }
    }
}
