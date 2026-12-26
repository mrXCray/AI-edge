# NVIDIA DLSS 5 Gets Open-Source Vulkan Reimplementation, Runs on RTX 40 GPUs and Even in Web Browsers

[Sebastian Castellanos](https://wccftech.com/author/sebastian/) •
Sep 23, 2026 at 02:43pm EDT

![An image showcasing NVIDIA's 'DLSS 5 Neural Rendering' with the text 'Now on Vulkan and WebGPU' and 'OpenDLSS-NR,' featuring graphics of enhanced architectural imagery.](https://cdn.wccftech.com/wp-content/uploads/2026/09/Feature-Image-6-728x410.jpg)

[NVIDIA's DLSS 5](https://wccftech.com/nvidia-dlss-5-launch-biggest-leap-in-rendering-powered-by-neural-technology-lifelike-visuals/) has already attracted considerable attention from the modding community, and developer *MAAN* has now released *OpenDLSS-NR*, an **open-source Vulkan reimplementation of the technology's Neural Rendering network**. The project recreates the original 71-block neural network found in DLSS-NR runtime/DLL version 310.8.0, with the developer **claiming bit-exact results against NVIDIA's implementation, including intermediate outputs rather than just the final rendered image**.

> I reverse engineered and reimplemented DLSS 5's neural rendering in Vulkan, from the architecture down to the last rounding.
> same input, same output as Nvidia's DLSS5, 7.8ms per 1080P on RTX 4070 super
> code and docs : [https://t.co/4IF4S7hv29](https://t.co/4IF4S7hv29)
>
> — MAAN (@maanalaolaqy) [September 21, 2026](https://x.com/maanalaolaqy/status/2102069690067509286?ref_src=twsrc%5Etfw)

Unlike DLSS Super Resolution, which reconstructs higher-resolution images from lower-resolution inputs, DLSS 5 Neural Rendering operates on an already rendered frame, enhancing its appearance with AI-generated detail and adjustments to lighting, materials, and facial features. *OpenDLSS-NR* reproduces this process using a [U-Net](https://en.wikipedia.org/wiki/U-Net) architecture combining shifted-window transformers with a global [Vision Transformer (ViT)](https://en.wikipedia.org/wiki/Vision_transformer), FP8 [activations](https://en.wikipedia.org/wiki/Activation_function), FP16 [accumulation](https://www.hopsworks.ai/dictionary/gradient-accumulation), and approximately 141 MiB of [model weights](https://en.wikipedia.org/wiki/Open_weights).

The implementation also includes optimized [PTX](https://en.wikipedia.org/wiki/Parallel_Thread_Execution) [kernels](https://modal.com/gpu-glossary/device-software/kernel) for NVIDIA's Tensor Cores, alongside [GLSL](https://en.wikipedia.org/wiki/OpenGL_Shading_Language) compute shaders. *MAAN* has shared preliminary performance results obtained with an RTX 4070 SUPER, revealing the following execution times for the complete network:

| Resolution | Execution Time |
| --- | --- |
| 768 × 768 | 2.8 ms |
| 1920 × 1080 | 7.8 ms |
| 2560 × 1440 | 12.6 ms |
| 3840 × 2160 | 29.3 ms |

These figures represent the minimum execution times recorded across 40 frames, rather than average frame times. They nevertheless demonstrate that the reimplementation can execute on Ada Lovelace hardware, whereas NVIDIA officially supports DLSS 5 on GeForce RTX 50 Series GPUs, with planned official support for RTX 40 Series GPUs in the future.

Perhaps even more interestingly, OpenDLSS-NR includes an independent [WebGPU](https://en.wikipedia.org/wiki/WebGPU) implementation that reproduces the same neural network without relying on NVIDIA Tensor Cores or native FP8 support. **This potentially opens the door to running the technology on other GPU architectures and platforms, although performance remains substantially lowe**r. *MAAN* reports an execution time of **72 ms** at 512 × 512 with the WebGPU implementation, compared to approximately **2.7 ms** with the optimized native implementation.

![](https://raw.githubusercontent.com/maanHimself/OpenDLSS-NR/refs/heads/main/docs/images/cowboy-gramps-nr-on.jpg)

*DLSS 5 NR OFF vs. ON comparison. Source: [OpenDLSS-NR GitHub page](https://github.com/maanHimself/OpenDLSS-NR/blob/main/docs/images/cowboy-gramps-nr-on.jpg)*

There are, however, some important limitations. **The repository does not distribute NVIDIA's proprietary model weights, which users must supply separately**. Furthermore, ***OpenDLSS-NR* is currently a** **standalone implementation rather than a ready-to-install mod for existing games**. It includes a demonstration renderer based on Google's *[Filament](https://github.com/google/filament)* engine, complete with motion vectors and temporal feedback, but does not implement DLSS Super Resolution.

Nevertheless, the project represents an interesting development for the modding community, particularly as enthusiasts continue experimenting with bringing NVIDIA's latest neural rendering technologies to older RTX GPUs and alternative hardware.

*OpenDLSS-NR* is available on [*GitHub*](https://github.com/maanHimself/OpenDLSS-NR) under the MIT license, with additional information and demonstrations available through [*MAAN*'s original X post](https://x.com/maanalaolaqy/status/2102069690067509286).
