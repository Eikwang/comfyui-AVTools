import torch
import comfy.model_management
import comfy.utils
import node_helpers
from comfy_api.latest import io, ComfyExtension
from typing_extensions import override


class PainterI2V(io.ComfyNode):
    """增强版 Wan2.2 图生视频节点，专门解决 4 步 LoRA 慢动作问题"""
    
    @classmethod
    def define_schema(cls):
        return io.Schema(
            node_id="PainterI2V",
            category="conditioning/video_models",
            display_name="🎨 Painter 图生视频 (Wan2.2)",
            inputs=[
                io.Conditioning.Input("positive", display_name="正向提示词"),
                io.Conditioning.Input("negative", display_name="负向提示词"),
                io.Vae.Input("vae", display_name="VAE"),
                io.Int.Input("width", default=832, min=16, max=4096, step=16, display_name="宽度",
                            tooltip="视频宽度（像素），必须是16的倍数"),
                io.Int.Input("height", default=480, min=16, max=4096, step=16, display_name="高度",
                            tooltip="视频高度（像素），必须是16的倍数"),
                io.Int.Input("length", default=81, min=1, max=4096, step=4, display_name="帧数",
                            tooltip="视频帧数，Wan2.2模型建议值为81帧"),
                io.Int.Input("batch_size", default=1, min=1, max=4096, display_name="批次大小"),
                io.Float.Input("motion_amplitude", default=1.15, min=1.0, max=2.0, step=0.05, display_name="运动幅度",
                            tooltip="运动幅度增强系数，值越大视频动态越强"),
                io.ClipVisionOutput.Input("clip_vision_output", display_name="CLIP视觉输出", optional=True),
                io.Image.Input("start_image", display_name="首帧图像", optional=True),
            ],
            outputs=[
                io.Conditioning.Output(display_name="正向提示词"),
                io.Conditioning.Output(display_name="负向提示词"),
                io.Latent.Output(display_name="Latent"),
            ]
        )

    @classmethod
    def execute(cls, positive, negative, vae, width, height, length, batch_size,
                motion_amplitude=1.15, start_image=None, clip_vision_output=None) -> io.NodeOutput:
        latent = torch.zeros([batch_size, 16, ((length - 1) // 4) + 1, height // 8, width // 8], 
                           device=comfy.model_management.intermediate_device())
        
        if start_image is not None:
            start_image = start_image[:1]
            start_image = comfy.utils.common_upscale(
                start_image.movedim(-1, 1), width, height, "bilinear", "center"
            ).movedim(1, -1)
            
            image = torch.ones((length, height, width, start_image.shape[-1]), 
                             device=start_image.device, dtype=start_image.dtype) * 0.5
            image[0] = start_image[0]
            
            concat_latent_image = vae.encode(image[:, :, :, :3])
            
            mask = torch.ones((1, 1, latent.shape[2], concat_latent_image.shape[-2], 
                             concat_latent_image.shape[-1]), 
                            device=start_image.device, dtype=start_image.dtype)
            mask[:, :, 0] = 0.0
            
            if motion_amplitude > 1.0:
                base_latent = concat_latent_image[:, :, 0:1]
                gray_latent = concat_latent_image[:, :, 1:]
                
                diff = gray_latent - base_latent
                diff_mean = diff.mean(dim=(1, 3, 4), keepdim=True)
                diff_centered = diff - diff_mean
                scaled_latent = base_latent + diff_centered * motion_amplitude + diff_mean
                
                scaled_latent = torch.clamp(scaled_latent, -6, 6)
                concat_latent_image = torch.cat([base_latent, scaled_latent], dim=2)
            
            positive = node_helpers.conditioning_set_values(
                positive, {"concat_latent_image": concat_latent_image, "concat_mask": mask}
            )
            negative = node_helpers.conditioning_set_values(
                negative, {"concat_latent_image": concat_latent_image, "concat_mask": mask}
            )

            ref_latent = vae.encode(start_image[:, :, :, :3])
            positive = node_helpers.conditioning_set_values(positive, {"reference_latents": [ref_latent]}, append=True)
            negative = node_helpers.conditioning_set_values(negative, {"reference_latents": [torch.zeros_like(ref_latent)]}, append=True)

        if clip_vision_output is not None:
            positive = node_helpers.conditioning_set_values(positive, {"clip_vision_output": clip_vision_output})
            negative = node_helpers.conditioning_set_values(negative, {"clip_vision_output": clip_vision_output})

        out_latent = {}
        out_latent["samples"] = latent
        return io.NodeOutput(positive, negative, out_latent)


class PainterI2VExtension(ComfyExtension):
    @override
    async def get_node_list(self) -> list[type[io.ComfyNode]]:
        return [PainterI2V]

async def comfy_entrypoint() -> PainterI2VExtension:
    return PainterI2VExtension()


NODE_CLASS_MAPPINGS = {
    "PainterI2V": PainterI2V,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "PainterI2V": "🎨 Painter 图生视频 (Wan2.2)",
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
