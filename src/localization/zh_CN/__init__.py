# 中文本地化定义文件
# 此文件包含所有节点、参数和选项的中文翻译

LOCALIZATION = {
    "display_names": {
        # 视频生成节点
        "PainterI2V": "🎨 Painter 图生视频 (Wan2.2)",
        "PainterI2VAdvanced": "🎨 Painter 高级图生视频",
        "PainterAI2V": "🎵 Painter 音频驱动视频",
        "PainterLTX2V": "🎬 Painter LTX 视频生成",
        "PainterLTX2VPlus": "🎬 Painter LTX 视频增强版",
        "PainterLongVideo": "🎞️ Painter 长视频生成",
        "PainterFLF2V": "🎞️ Painter 首尾帧视频",
        
        # 图像编辑节点
        "PainterFluxImageEdit": "🖼️ Painter Flux 图像编辑",
        "PainterQwenImageEdit": "🖼️ Painter Qwen 图像编辑",
        "PainterQwenImageEditPlus": "🖼️ Painter Qwen 图像编辑增强版",
        
        # 视频处理节点
        "PainterVideoCombine": "🎬 Painter 视频合并",
        "PainterMultiF2V": "🎞️ Painter 多功能图生视频",
        "PainterCombineFromBatch": "📦 Painter 批次帧合并",
        "PainterPrompt": "📝 Painter 提示词列表",
        
        # 采样器节点
        "PainterSampler": "⚡ Painter 双模型采样器",
        "PainterSamplerLTXV": "⚡ Painter LTXV 采样器",
        
        # 工具节点
        "VideoInfoSource": "ℹ️ 视频信息 (源)",
        "VideoInfoLoaded": "ℹ️ 视频信息 (加载)",
    },
    
    "categories": {
        "conditioning/video_models": "🎬 视频模型条件处理",
        "latent/video/ltxv": "🌀 Latent/LTX 视频",
        "video/painter": "🎞️ 画家视频生成",
        "advanced/conditioning": "⚙️ 高级条件处理",
        "Painter/Video": "🎬 画家视频处理",
        "Painter/Wan": "🎨 Wan 模型工具",
        "sampling/painter": "⚡ 画家采样器",
        "sampling": "⚡ 采样器",
        "VideoInfo": "ℹ️ 视频信息",
    },
    
    "parameters": {
        # 通用参数
        "width": {
            "display_name": "宽度",
            "tooltip": "视频宽度（像素），必须是16的倍数，范围：16-4096"
        },
        "height": {
            "display_name": "高度",
            "tooltip": "视频高度（像素），必须是16的倍数，范围：16-4096"
        },
        "length": {
            "display_name": "帧数",
            "tooltip": "视频帧数，Wan2.2模型建议值为81帧（4的倍数加1），范围：1-4096"
        },
        "batch_size": {
            "display_name": "批次大小",
            "tooltip": "同时生成的视频数量，范围：1-4096"
        },
        "fps": {
            "display_name": "帧率",
            "tooltip": "输出视频的帧率，范围：1-240 fps"
        },
        
        # 视频生成参数
        "motion_amplitude": {
            "display_name": "运动幅度",
            "tooltip": "运动幅度增强系数，值越大视频动态越强。1.0为原始效果，2.0为高动态效果"
        },
        "start_image": {
            "display_name": "首帧图像",
            "tooltip": "视频的第一帧图像，用于控制视频起始内容"
        },
        "end_image": {
            "display_name": "尾帧图像",
            "tooltip": "视频的最后一帧图像，用于控制视频结束内容"
        },
        "color_protect": {
            "display_name": "颜色保护",
            "tooltip": "启用后防止生成过程中出现色偏问题"
        },
        "correct_strength": {
            "display_name": "校正强度",
            "tooltip": "颜色校正的强度，值越大校正越明显，范围：0.0-0.3"
        },
        
        # 音频参数
        "audio_encoder_output": {
            "display_name": "音频编码输出",
            "tooltip": "音频编码器输出的特征，用于驱动唇形同步"
        },
        "audio_scale": {
            "display_name": "音频缩放",
            "tooltip": "音频特征的缩放系数，控制音频对视频的影响程度"
        },
        "motion_frame": {
            "display_name": "运动帧数",
            "tooltip": "用于运动上下文的先前帧数，范围：1-33"
        },
        
        # 视频处理参数
        "images": {
            "display_name": "图像序列",
            "tooltip": "要合并为视频的图像序列"
        },
        "format": {
            "display_name": "输出格式",
            "tooltip": "视频输出格式：MP4（高质量）、WebM（轻量）、GIF（动图）"
        },
        "filename_prefix": {
            "display_name": "文件名前缀",
            "tooltip": "输出文件的前缀名称"
        },
        "audio": {
            "display_name": "音频",
            "tooltip": "要合并到视频中的音频文件"
        },
        
        # 采样器参数
        "high_model": {
            "display_name": "高噪声模型",
            "tooltip": "用于高噪声阶段（steps 0-2）的模型"
        },
        "low_model": {
            "display_name": "低噪声模型",
            "tooltip": "用于低噪声阶段（steps 2-结束）的模型"
        },
        "noise_seed": {
            "display_name": "噪声种子",
            "tooltip": "随机噪声的种子值，用于控制生成结果的随机性"
        },
        "steps": {
            "display_name": "采样步数",
            "tooltip": "采样过程的迭代步数，范围：1-10000"
        },
        "cfg": {
            "display_name": "CFG 强度",
            "tooltip": "分类器自由引导强度，值越高生成结果越符合提示词"
        },
        "sampler_name": {
            "display_name": "采样器",
            "tooltip": "使用的采样算法，不同采样器有不同特点"
        },
        "scheduler": {
            "display_name": "调度器",
            "tooltip": "噪声调度器，控制每步的噪声水平"
        },
        "high_cfg": {
            "display_name": "高噪声 CFG",
            "tooltip": "高噪声阶段的 CFG 强度"
        },
        "low_cfg": {
            "display_name": "低噪声 CFG",
            "tooltip": "低噪声阶段的 CFG 强度"
        },
        "switch_at_step": {
            "display_name": "切换步数",
            "tooltip": "从高噪声模型切换到低噪声模型的步数"
        },
        
        # 图像编辑参数
        "prompt": {
            "display_name": "提示词",
            "tooltip": "描述期望生成内容的文本提示"
        },
        "image1": {
            "display_name": "图像1",
            "tooltip": "第一张参考图像"
        },
        "image2": {
            "display_name": "图像2",
            "tooltip": "第二张参考图像"
        },
        "image3": {
            "display_name": "图像3",
            "tooltip": "第三张参考图像"
        },
        "image1_mask": {
            "display_name": "图像1遮罩",
            "tooltip": "第一张图像的遮罩，用于局部编辑"
        },
        "background": {
            "display_name": "背景图像",
            "tooltip": "背景参考图像"
        },
        "vae": {
            "display_name": "VAE",
            "tooltip": "变分自编码器，用于图像编码和解码"
        },
        
        # 视频信息参数
        "video": {
            "display_name": "视频",
            "tooltip": "输入的视频数据"
        },
    },
    
    "descriptions": {
        # 节点描述
        "PainterI2V": "增强版图生视频节点，专门解决 Wan2.2 模型在 4 步 LoRA（如 lightx2v）下出现的慢动作问题，同时保持亮度稳定。",
        "PainterI2VAdvanced": "高级图生视频节点，在基础版基础上增加了后处理色偏预防功能，适合双采样器工作流。",
        "PainterAI2V": "基于 InfiniteTalk 的音频驱动视频生成节点，支持双说话人模式，可根据音频自动生成唇形同步视频。支持调节 FPS 同步和首尾帧。",
        "PainterLTX2V": "LTX-Video 视频 latent 生成节点，支持可选的首帧和尾帧控制，可选择是否生成音频 latent。",
        "PainterLTX2VPlus": "PainterLTX2V 的增强版本，额外支持 latent 上采样和缩放功能，提供更灵活的输出控制。",
        "PainterLongVideo": "专为长视频设计的生成节点，支持多段视频连接，可使用 previous_video、start_image、end_image 等多种方式控制视频生成。",
        "PainterFLF2V": "首尾帧视频生成节点，使用反向结构斥力算法动态增强视频运动效果，可自定义增强强度以获得更平滑自然的运动。",
        "PainterFluxImageEdit": "基于 Flux 模型的图像编辑节点，支持最多 3 张参考图像。可用于图像编辑或文生图（不提供图像时）。",
        "PainterQwenImageEdit": "基于 Qwen-VL 模型的图像编辑节点，支持最多 8 张参考图像，适合复杂的多图像参考场景。",
        "PainterQwenImageEditPlus": "PainterQwenImageEdit 的增强版本，提供像素级精确控制，支持遮罩编辑和多种宽高比模式。",
        "PainterVideoCombine": "视频合并节点，将图像序列合成为视频，支持添加音频。支持 MP4、WebM、GIF 三种输出格式。",
        "PainterMultiF2V": "多功能图生视频节点，支持分段生成多段视频，每段可使用不同的提示词，适合复杂视频创作。",
        "PainterCombineFromBatch": "批次帧合并工具，用于合并批次生成的帧。",
        "PainterPrompt": "提示词列表生成工具，用于将单个提示词转换为列表格式。",
        "PainterSampler": "双模型串联采样器，完全复现官方 KSamplerAdvanced 的生成效果，支持高噪声和低噪声阶段使用不同模型。",
        "PainterSamplerLTXV": "专为 LTXV 设计的采样器节点，支持音视频 latent 分离和外部 sigma 输入，提供更精细的采样控制。",
        "VideoInfoSource": "视频信息获取节点，输出视频源文件的帧率、帧数、宽度、高度等信息。",
        "VideoInfoLoaded": "视频信息获取节点，输出已加载视频的帧率、帧数、宽度、高度等信息。",
    }
}
