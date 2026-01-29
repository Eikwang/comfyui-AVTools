from .video_generation import (
    PainterI2V,
    PainterI2VAdvanced,
    PainterAI2V,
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
)

from .sampling import (
    PainterSampler,
    PainterSamplerLTXV,
)

from .utils import (
    VideoInfoSource,
    VideoInfoLoaded,
)


NODE_CLASS_MAPPINGS = {
    # 视频生成节点
    "PainterI2V": PainterI2V,
    "PainterI2VAdvanced": PainterI2VAdvanced,
    "PainterAI2V": PainterAI2V,
    "PainterLTX2V": PainterLTX2V,
    "PainterLTX2VPlus": PainterLTX2VPlus,
    "PainterLongVideo": PainterLongVideo,
    "PainterFLF2V": PainterFLF2V,
    
    # 图像编辑节点
    "PainterFluxImageEdit": PainterFluxImageEdit,
    "PainterQwenImageEdit": PainterQwenImageEdit,
    "PainterQwenImageEditPlus": PainterQwenImageEditPlus,
    
    # 视频处理节点
    "PainterVideoCombine": PainterVideoCombine,
    "PainterMultiF2V": PainterMultiF2V,
    "PainterCombineFromBatch": PainterCombineFromBatch,
    "PainterPrompt": PainterPrompt,
    
    # 采样器节点
    "PainterSampler": PainterSampler,
    "PainterSamplerLTXV": PainterSamplerLTXV,
    
    # 工具节点
    "VideoInfoSource": VideoInfoSource,
    "VideoInfoLoaded": VideoInfoLoaded,
}


NODE_DISPLAY_NAME_MAPPINGS = {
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
}


__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
