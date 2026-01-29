class VideoInfoSource:
    """视频源信息获取节点"""
    
    @classmethod
    def INPUT_TYPES(s):
        return {
                "required": {
                    "video": ("VHS_VIDEOINFO",),
                    }
                }

    CATEGORY = "AVTools/工具/信息"
    DISPLAY_NAME = "ℹ️ 视频信息 (源)"

    RETURN_TYPES = ("FLOAT","INT", "INT", "INT")
    RETURN_NAMES = (
        "fps",
        "帧数",
        "宽度",
        "高度",
    )
    FUNCTION = "get_video_info"

    def get_video_info(self, video):
        keys = ["fps", "frame_count", "width", "height"]
        
        source_info = []

        for key in keys:
            source_info.append(video[f"source_{key}"])

        return (*source_info,)


class VideoInfoLoaded:
    """视频加载信息获取节点"""
    
    @classmethod
    def INPUT_TYPES(s):
        return {
                "required": {
                    "video": ("VHS_VIDEOINFO",),
                    }
                }

    CATEGORY = "AVTools/工具/信息"
    DISPLAY_NAME = "ℹ️ 视频信息 (加载)"

    RETURN_TYPES = ("FLOAT","INT", "INT", "INT")
    RETURN_NAMES = (
        "fps",
        "帧数",
        "宽度",
        "高度",
    )
    FUNCTION = "get_video_info"

    def get_video_info(self, video):
        keys = ["fps", "frame_count", "width", "height"]
        
        loaded_info = []

        for key in keys:
            loaded_info.append(video[f"loaded_{key}"])

        return (*loaded_info,)


NODE_CLASS_MAPPINGS = {
    "VideoInfoSource": VideoInfoSource,
    "VideoInfoLoaded": VideoInfoLoaded,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "VideoInfoSource": "ℹ️ 视频信息 (源)",
    "VideoInfoLoaded": "ℹ️ 视频信息 (加载)",
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
