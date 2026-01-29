from .video_generation import (
    PainterI2V,
    PainterI2VAdvanced,
    PainterAI2V,
    PainterAV2V,
    PainterLTX2V,
    PainterLTX2VPlus,
    PainterLongVideo,
    PainterFLF2V,
)

from .image_editing import (
    PainterFluxImageEdit,
    PainterQwenImageEdit,
    PainterQwenImageEditPlus,
)

from .video_processing import (
    PainterVideoCombine,
    PainterMultiF2V,
    PainterCombineFromBatch,
    PainterPrompt,
    PainterVideoUpscale,
)

from .sampling import (
    PainterSampler,
    PainterSamplerLTXV,
)

from .utils import (
    VideoInfoSource,
    VideoInfoLoaded,
    PainterAudioCut,
)


NODE_CLASS_MAPPINGS = {
    # 视频生成/Wan2.2
    "PainterI2V": PainterI2V,
    "PainterI2VAdvanced": PainterI2VAdvanced,
    "PainterAI2V": PainterAI2V,
    "PainterAV2V": PainterAV2V,
    
    # 视频生成/LTX-Video
    "PainterLTX2V": PainterLTX2V,
    "PainterLTX2VPlus": PainterLTX2VPlus,
    
    # 视频生成/长视频
    "PainterLongVideo": PainterLongVideo,
    
    # 视频生成/首尾帧
    "PainterFLF2V": PainterFLF2V,
    
    # 图像编辑/Flux
    "PainterFluxImageEdit": PainterFluxImageEdit,
    
    # 图像编辑/Qwen
    "PainterQwenImageEdit": PainterQwenImageEdit,
    "PainterQwenImageEditPlus": PainterQwenImageEditPlus,
    
    # 视频处理/合并
    "PainterVideoCombine": PainterVideoCombine,
    
    # 视频处理/多功能
    "PainterMultiF2V": PainterMultiF2V,
    "PainterCombineFromBatch": PainterCombineFromBatch,
    "PainterPrompt": PainterPrompt,
    
    # 采样器/双模型
    "PainterSampler": PainterSampler,
    
    # 采样器/LTXV
    "PainterSamplerLTXV": PainterSamplerLTXV,
    
    # 工具/信息
    "VideoInfoSource": VideoInfoSource,
    "VideoInfoLoaded": VideoInfoLoaded,
    
    # 工具/音频
    "PainterAudioCut": PainterAudioCut,
}


NODE_DISPLAY_NAME_MAPPINGS = {
    # 视频生成/Wan2.2
    "PainterI2V": "🎨 Painter 图生视频 (Wan2.2)",
    "PainterI2VAdvanced": "🎨 Painter 高级图生视频",
    "PainterAI2V": "🎵 Painter 音频驱动视频",
    "PainterAV2V": "🎬 Painter 音视频转换",
    
    # 视频生成/LTX-Video
    "PainterLTX2V": "🎬 Painter LTX 视频生成",
    "PainterLTX2VPlus": "🎬 Painter LTX 视频增强版",
    
    # 视频生成/长视频
    "PainterLongVideo": "🎞️ Painter 长视频生成",
    
    # 视频生成/首尾帧
    "PainterFLF2V": "🎞️ Painter 首尾帧视频",
    
    # 图像编辑/Flux
    "PainterFluxImageEdit": "🖼️ Painter Flux 图像编辑",
    
    # 图像编辑/Qwen
    "PainterQwenImageEdit": "🖼️ Painter Qwen 图像编辑",
    "PainterQwenImageEditPlus": "🖼️ Painter Qwen 图像编辑增强版",
    
    # 视频处理/合并
    "PainterVideoCombine": "🎬 Painter 视频合并",
    
    # 视频处理/多功能
    "PainterMultiF2V": "🎞️ Painter 多功能图生视频",
    "PainterCombineFromBatch": "📦 Painter 批次帧合并",
    "PainterPrompt": "📝 Painter 提示词列表",
    
    # 采样器/双模型
    "PainterSampler": "⚡ Painter 双模型采样器",
    
    # 采样器/LTXV
    "PainterSamplerLTXV": "⚡ Painter LTXV 采样器",
    
    # 工具/信息
    "VideoInfoSource": "ℹ️ 视频信息 (源)",
    "VideoInfoLoaded": "ℹ️ 视频信息 (加载)",
    
    # 工具/音频
    "PainterAudioCut": "🔊 Painter 音频裁剪",
}


__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
