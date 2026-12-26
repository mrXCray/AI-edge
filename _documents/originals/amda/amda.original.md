# Show HN: AMDA – Run CUDA Binaries on AMD GPUs Without ROCm (10 MB, Pure Rust)

Hacker News, 2026-12-15. Posted by cleett. 204 points and 60 comments at the time of capture.

Link in the post: <https://github.com/cleett/amda>

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

Hi HN,

I built AMDA, a clean-room CUDA-compatible GPU stack for AMD GPUs written from scratch in std-only Rust (zero external crates, zero /opt/rocm userspace libraries, zero nvcc).

The goal was to see what happens if you skip the 10-25 GB HIP -> CLR -> ROCr -> Thunk stack entirely and talk directly to Linux /dev/kfd and 64-byte HSA AQL user-mode queues, while owning the compiler, graph planner, and drop-in CUDA/cuBLAS/cuBLASLt/NCCL/NVML shims in one 10 MB runtime.

How it beats Stock ROCm on unmodified CUDA binaries:

1. Direct /dev/kfd + AQL dispatch: pre-baked single-doorbell CUDA Graphs run at ~2.69 us/node instead of traversing four userspace layers per kernel. Each queue's amd_queue_t metadata is isolated in its own 2 MiB GPUVM PDE with shared per-device KFD scratch and queue pooling (5/5 stress runs, 0 dmesg faults).

2. Cross-boundary graph fusion: because AMDA owns both the PTX/IR loader and ExecutionGraph, it intercepts sequences across PTX + cuBLAS/GGML boundaries (RMSNorm, Q+K+V projections, RoPE + KV set_rows, FFN Gate/Up + SwiGLU, GEMM + epilogue) and fuses whole transformer decode layers into single dispatches. HIP -> ROCr cannot do this on opaque precompiled HSACO blobs.

3. Tiered JIT + AOT + CDNA3 .s microkernels:
• Tier 0: pure-Rust divergence analysis, register allocator, and native GFX9/10/11/12 ISA encoder (54-134 us cold compile, zero LLVM).
• Embedded AOT: 42 LZ4-compressed multi-SKU HSACOs (4.2 MB) across gfx942, gfx1100/1103/1151, and gfx1200/1201, including zero-spill INT8-MFMA/WMMA MMQ, GQA FlashAttention-2, and 6-shape 8-wave .s CDNA3 GEMM/FP8/Split-K kernels.
• Zero-nvcc .cu frontend (amda cc / amda-nvcc): compiles C++17/20 .cu sources via upstream Clang 18-22 straight to AMDGPU ELF64.

Same-GPU numbers vs. Stock ROCm (HIP 7.17 / hipBLASLt / ggml-hip), running an unmodified llama.cpp CUDA binary via LD_LIBRARY_PATH (0 /opt/rocm deps, 100% greedy token parity):

• MI300X Qwen2.5-0.5B Q4_0: 1,007.3 tok/s tg128 (1.28x vs 788.3), 20,214.5 tok/s pp128 (1.25x vs 16,111.4)
• MI300X Qwen2.5-7B Q4_0: 14,970.5 tok/s pp512 (1.19x vs 12,586.0), 337.3 tok/s tg64 (1.12x vs 302.3)
• MI300X GEMM: 248.2 TF/s 1024^3 FP16 (1.02x vs 243.6), 747.5 TF/s 4096^3 FP16 & 1,365.6 TF/s FP8 (0.98x)
• MI325X GEMM & FA2: 834.1 TF/s 4096^3 BF16 (1.01x vs 828.8), 1,488.5 TF/s 4096^3 FP8 E4M3xE5M2 (0.99x vs 1,499.1), 264.9 TF/s GQA FlashAttention-2 (0 accuracy failures)

Full logs and hardware reports are in docs/hardware_reports/ (gfx942-20261215-m88.md and gfx942-20261215-m87.md) and docs/BENCHMARKS.md.

What it does not do yet (honest caveats):

• No cuDNN, cuFFT, cuSPARSE, or raw NVIDIA SASS (cubin) binary translation. It targets PTX/fatbins, BLAS/NCCL/NVML ABI interception, and .cu source builds via amda-nvcc.
• Physical silicon numbers so far are all gfx942 (MI300X/MI325X). RDNA3/3.5/4 (gfx1100, gfx1151 128 GB Strix Halo, gfx1200/1201) Wave32 WMMA kernels and ELF/ISA encodings are verified through LLVM + our in-process Virtual AMD GPU (MockBackend), but we need real consumer/APU hardware reports.
• 8-GPU direct xGMI4 One-Shot/Two-Shot collectives (libnccl.so.2) and fused TP decode graphs are implemented and AOT-bundled, awaiting 8x MI300X cloud availability for live head-to-head runs against RCCL.

It is Apache-2.0 licensed, and you can build and run the full test suite on macOS or Linux without an AMD GPU using MockBackend (cargo test --workspace). If you have a Linux box with an RX 7900, RX 9070, Radeon 780M, or 128 GB Strix Halo and /dev/kfd, running ./scripts/hardware_report.sh and opening a PR with the output would be huge.

Happy to dig into /dev/kfd queue quirks, CDNA3 .s scheduling, PTX-to-Wave64 lowering, or clean-room CUDA ABI details!

### 2

> first off, really love seeing people come up with these sorts of things.
>
> > awaiting 8x MI300X cloud availability for live head-to-head runs against RCCL
>
> hot aisle has 8x mi300x available on-demand. disclosure, ceo.

Just created an account on Hot Aisle under the team name AMDA. We'd love to get sponsored—if you're open to it, I'll make sure Hot Aisle is right at the top of our sponsor list.

### 3

> sounds impressive, congrats! could you share a sense of the effort it took to get to this point?

It took ~3.5 weeks of my free time. I built an in-process Virtual AMD GPU and LLVM ISA tests up front so ~90% of the compiler, PTX lowering, and graph-fusion work ran locally on an Intel iMac, using short-lived ~$2/hr MI300X/MI325X instances on AMD Developer Cloud just for scripted bringup and benchmarks.
Hardest parts: initial `/dev/kfd` bringup, CDNA3 GPUVM/queue-lifetime faults, whole-layer CUDA Graph fusion for `llama.cpp`, and hand-scheduled 8-wave GEMM microkernels to close the gap with hipBLASLt.

### 4

> we don't usually give out credit these days, but it is holidays and i just threw $250 into your account which will get you started with an 8x for ~8 hours. hope that helps. cheers. =)

Credit well received—thank you so much! Spinning up instances now. Really appreciate it. Happy holidays, and Hot Aisle is already up at the top of our sponsor list ;)

### 5

> Super cool and clever.  How does this deal with the inherent differences of how CUDA breaks down Thread/Block/Grid/Warp work compared to AMD Wavefront?

sub-warp emulation + 2x32->64 warp-packing buys full PTX correctness and eliminates the 50% lane-waste cliff on general kernels, while native Wave64 library/graph interception is what actually lets AMDA match hipBLASLt and beat Stock ROCm on llama.cpp.

### 6

> if this is reliable and stable. then AMD should hire a new team to write their drivers. How come a third-party cuda compatibility level runs faster than AMD native tool chain?

I'm seriously available, also I'm working on amdriver too, stay tuned

### 7

> Claude's prose makes me sick, it infuriates me every time I see it. This weird personification/pronoun/storytelling thing is a dead giveaway.
>
> I couldn't care less about vibecoded software, but LLM-authored English writing is just atrocious.
>
> "What it X"
>
> "It is Y"
>
> "How it Z"

English isn't my first language, and I'll be the first to admit I suck at writing. I used an LLM because my priority was making sure the description clearly explains what the project is and does. If the phrasing isn't your style, nobody's forcing you to read it. Did you major in English literature?

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 500 words. Names are omitted.*

### Reader 1

I gave this a try with my 7900 XT and I instantly get a GPU crash when trying the bundled demo app. Possible the problem is I'm on an older kernel (6.8.0), but not an encouraging first experience.

### Reader 2

Okay, this is seriously cool. I've long since wondered why AMD didn't provide something like this (namely, a relatively thin direct translation layer) instead of just the relatively heavyweight ROCm, and assumed I was just misunderstanding the problem space. I'll go submit a hardware report for my AMD GPUs and will be keeping an eye on this!

### Reader 3

if this is reliable and stable. then AMD should hire a new team to write their drivers. How come a third-party cuda compatibility level runs faster than AMD native tool chain?
