---
license: apache-2.0
language:
- en
- zh
base_model:
- timekettle/Babelfish-SimulST
pipeline_tag: audio-text-to-text
library_name: llama.cpp
tags:
- AX8860
- Axera
- Babelfish
- SimulST
- Qwen3-Omni
- MoE
- NVFP4
- Speech-Translation
- llama.cpp
---

# Babelfish-30B-A3B on AX8860 (`llama.cpp` + `ggml-axera`)

中文 | [English](README_EN.md)

在爱芯 **AX8860**（4 核 NPU 独享）上使用 `llama.cpp`（`ggml-axera` 后端）运行 **Babelfish-30B-A3B** —— 中英双向语音同声传译模型（48 层 GQA MoE 128 专家 Top-8 + 32 层 Whisper-Conv 音频编码器），支持最长 **65,536** 上下文与 **1–8 路多并发 OpenAI 兼容服务**（音文混合并发 + Prompt 缓存复用）。

---

## 1. 性能实测

> 环境与口径：AX8860（4 核 NPU 独享，8533 MT/s DDR，建议可用 CMM ≥ 24 GiB），Linux SDK `V0.9.0+`（`cat /proc/ax_proc/version`），`-ngl 99 --temp 0`，`cache_prompt=False`（除非注明），`GGML_AXERA_ASYNC=1`。

### 1.1 单用户速度（`N=1`）

| 场景（`N=1`） | 输入规格 / 样例 | **单用户速度** | 首字延迟 (TTFT) | 端到端 / 说明 |
|---|---|---:|---:|---|
| **纯文本解码** | 短 Prompt `p=19 / 150 / 439` | **48.71–48.95 t/s** | **167.0 / 201.7 / 365.5 ms** | 48L 融合 Decode + 片上 Argmax |
| **语音同传**（`input_audio`） | `zh_birds_and_dinosaurs.wav`（`p=68`，热态） | **45.10–47.15 t/s** | **259.9 ms** | 端到端 **490 ms** |
| **音频编码器**（`audio.enc`） | `en_birds.wav`（4.32 s WAV，65 tokens） | — | — | NPU 耗时仅 **31.8 ms** |
| **长文本 Prefill** | `p=1,210`（`prefill256`） / `2,510` / `4,200`（`prefill4096`） | **1,303.4 / 1,422.9 / 1,305.6 t/s** | — | 分级短 / 长 Prefill 核 |

- **冷启动就绪**：多模态服务 **13.75 s**（纯文本 CLI **9.63 s**；5 个 `.axmodel` 核加载仅 **1.53–1.55 s**，`pread` + NEON NVFP4 解包 + 并行 CMM flush）。
- **上下文上限**：**65,536 tokens**（256-token 分页 BF16 KV Cache，按 `-c` 按需分配）。

### 1.2 多并发服务速度（`-np 8 -kvu`）

| 并发场景 | 并发路数 | **单用户均速** | **聚合 Decode 吞吐** | TTFT | 墙钟耗时 | 备注 |
|---|---:|---:|---:|---:|---:|---|
| **纯文本并发** | `N=4` | **35.51 t/s** | **142.04 t/s** | 449 ms | 2.20 s | 64 tokens/路 |
| **纯文本并发** | `N=8` | **23.83 t/s** | **190.62 t/s** | 653 ms | 3.35 s | 端到端有效吞吐 147.73 t/s |
| **音文混合并发** | `N=8`（4A+4T） | **28.34 t/s** | **226.74 t/s** | 1,389 ms | 3.53 s | 4 路音频 + 4 路文本 |
| **错峰并发**（4+4） | `4 + 4` | 早 **24.20** / 晚 **26.58 t/s** | 早 96.8 / 晚 **106.3 t/s** | 晚 494 ms | 4.38 s | 解码中途涌入 4 路新请求 |

> 口径说明：多并发 **单用户均速** 按 `聚合 Decode 吞吐 / 对应并发路数` 计算（其中 `N=4` 文本 35.51 t/s 与原实测单路均值一致）。

---

## 2. 快速开始（AX8860 开发板）

> [!IMPORTANT]
> 本仓库仅托管转换后的语言模型权重 `Babelfish-30B-A3B-NVFP4.gguf`（17.4 GB）。
> 音频编码器 `mmproj-Babelfish-30B-A3B-F16.gguf`（1.3 GB）**未经修改、不重复托管**，运行语音翻译或多模态服务前请从上游 [timekettle/Babelfish-SimulST](https://huggingface.co/timekettle/Babelfish-SimulST/blob/main/Babelfish-30B-A3B-GGUF/mmproj-Babelfish-30B-A3B-F16.gguf) 下载至本仓库根目录（纯文本模式 `-t` 无需下载）。

### 2.1 下载模型

```sh
# 1. 下载本仓库
hf download AXERA-TECH/Babelfish-30B-A3B-AX8860-llama.cpp --local-dir Babelfish-30B-A3B
cd Babelfish-30B-A3B

# 2. 下载上游官方音频编码器 mmproj（纯文本模式可跳过）
curl -L -o mmproj-Babelfish-30B-A3B-F16.gguf \
  https://huggingface.co/timekettle/Babelfish-SimulST/resolve/main/Babelfish-30B-A3B-GGUF/mmproj-Babelfish-30B-A3B-F16.gguf
```

<details>
<summary>备选：使用 hf CLI 下载 mmproj 与下载后完整性校验</summary>

```sh
# 使用 hf CLI 下载 mmproj
hf download timekettle/Babelfish-SimulST \
  Babelfish-30B-A3B-GGUF/mmproj-Babelfish-30B-A3B-F16.gguf \
  --local-dir . && mv Babelfish-30B-A3B-GGUF/mmproj-Babelfish-30B-A3B-F16.gguf . && rmdir Babelfish-30B-A3B-GGUF

# 完整性校验
md5sum -c WEIGHTS.md5
sha256sum -c SHA256SUMS
(cd kernels && md5sum -c kernels.md5)
# mmproj 期望 SHA-256: 27f6a4a39c17502e4a728f60020d12922d833e515f9e3bc01e5675acc354867b
sha256sum mmproj-Babelfish-30B-A3B-F16.gguf
```

</details>

### 2.2 一键运行

> HF 下载文件默认无执行权限，统一用 `sh run.sh` 调用（脚本会自动为 `bin/*` 补齐 `+x`）。

```sh
# ① 离线语音翻译（CLI）
sh run.sh examples/en_birds.wav "Translate the following English speech into Chinese."
# 示例输出：“很多人不把它们视为恐龙，因为它们有羽毛且会飞
sh run.sh examples/zh_birds_and_dinosaurs.wav "Translate the following Chinese speech into English."
# 示例输出：But birds still have many similarities with dinosaurs

# ② 启动 OpenAI 兼容服务
sh run.sh -s 8080                 # 单路服务（默认 -np 1, CTX=16384）
NP=8 sh run.sh -s 8080            # 8 路并发（自动启用 -kvu + 缓存复用，默认 CTX=32768 即每槽 4096）
NP=4 CTX=32768 sh run.sh -s 8080  # 自定义并发与上下文（最大 65536）

# ③ 纯文本推理（无需 mmproj）
sh run.sh -t "Please explain in 40 English words why birds are considered living dinosaurs." 80
```

### 2.3 OpenAI API 调用示例（音频 + 文本）

```python
import base64
from openai import OpenAI

client = OpenAI(api_key="not-needed", base_url="http://127.0.0.1:8080/v1")

with open("examples/en_birds.wav", "rb") as f:
    audio_b64 = base64.b64encode(f.read()).decode("utf-8")

resp = client.chat.completions.create(
    model="babelfish",
    temperature=0,
    max_tokens=128,
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "input_audio", "input_audio": {"data": audio_b64, "format": "wav"}},
                {"type": "text", "text": "Translate the following English speech into Chinese."},
            ],
        }
    ],
)
print(resp.choices[0].message.content)
```

---

## 3. 文件结构、运行开关与注意事项

- **使用说明**：运行时独占 AX8860 全部 4 个 NPU 核，请勿并发其他 NPU 任务；CMM 占用随 `-c` 增长，多并发请配合 `-kvu`。`Babelfish-30B-A3B-NVFP4.gguf`（MD5 `901fd8b04612ec8dec2c6fa3ee32c112`）采用 `ggml-axera` 专用 NVFP4 + `.scale` 布局，需使用本仓库 `bin/` 中静态编译的程序运行（仅依赖系统 `/opt/lib` 与 `libc`，零自定义 `.so`）。

<details>
<summary>展开：仓库目录结构</summary>

```text
Babelfish-30B-A3B-AX8860-llama.cpp/
├── Babelfish-30B-A3B-NVFP4.gguf          # 文本 MoE NVFP4 权重 (17.4 GB)
├── WEIGHTS.md5                           # NVFP4 GGUF MD5 校验值
├── SHA256SUMS                            # 轻量文件、脚本与静态二进制 SHA-256 清单
├── BIN_COMMIT                            # 对应 llama.cpp 提交 (ff1492834)
├── LICENSE / NOTICE                      # Apache-2.0 许可与声明
├── README.md / README_EN.md              # 中英文说明文档
├── run.sh                                # POSIX (/bin/sh) 一键运行脚本
├── bin/
│   ├── llama-mtmd-cli                    # 多模态音频/文本推理 CLI
│   ├── llama-server                      # OpenAI 兼容 HTTP 服务
│   └── llama-completion                  # 纯文本推理 CLI
├── kernels/
│   ├── babelfish_audio_enc.axmodel       # 32L 音频编码器 4 核 NPU kernel (3.9 MB)
│   ├── babelfish_prefill4096.axmodel     # 6L 复用 4096 行长 Prefill 核 (39 MB)
│   ├── babelfish_prefill256.axmodel      # 6L 复用 256 行短 Prefill 核 (9.6 MB)
│   ├── babelfish_decode1.axmodel         # 48L 融合 Decode + LM Head + 片上 Argmax (25 MB)
│   ├── babelfish_batch_decode8.axmodel   # 48L B=8 并发融合 Decode + 片上 Argmax (42 MB)
│   ├── manifest.json                     # kernel IO 契约清单 (5 roles)
│   └── kernels.md5                       # 5 个 .axmodel MD5 校验值
└── examples/
    ├── en_birds.wav                      # 英文样例音频 (4.32 s)
    └── zh_birds_and_dinosaurs.wav        # 中文样例音频
```

</details>

<details>
<summary>展开：可选运行期环境变量（所有优化默认开启，均可置 0 无损回退）</summary>

| 环境变量 | 默认值 | 回退值 | 说明 |
|---|---|---|---|
| `NP` | `1` | `1` | `run.sh -s` 并发槽位数（`1..8`；`NP>1` 自动启用 `-kvu` 且默认 `CTX=32768`） |
| `CTX` | `16384` / `32768` | — | 上下文长度（最大 `65536`） |
| `N_PREDICT` | `256` | — | 离线语音翻译 CLI 最大生成 token 数 |
| `GGUF` / `MMPROJ` | 仓库根路径 | — | 自定义主模型或 `mmproj` 路径 |
| `GGML_AXERA_ASYNC` | `1` | `0` | 异步 NPU 执行开关 |
| `GGML_AXERA_PREAD_LOAD` | `1` | `0` | 直接 `pread` + NEON NVFP4 解包 + 并行 CMM flush（`0` 回退 `mmap`） |
| `GGML_AXERA_SHORT_PREFILL_MAX` | `1280` | `0` | 走 `prefill.short`（`babelfish_prefill256.axmodel`）的最大 prompt token 数 |
| `GGML_AXERA_SMALL_BATCH` | `8` | `0` | 极短 prompt 走 `decode1` 的最大 token 阈值 |
| `GGML_AXERA_BATCH_SHORT_MAX` | `48` | `0` | 并发短 prompt 走 `batch_decode8` 锁步预填的最大 token 阈值 |
| `GGML_AXERA_PROF` | `0` | `0` | 置 `1` 在退出时打印 NPU 各阶段耗时统计 |

</details>

---

## 4. 参考源码与许可证

- **原始模型**：[timekettle/Babelfish-SimulST](https://huggingface.co/timekettle/Babelfish-SimulST)
- **AX8860 DSL Kernel 源码**：[ZHEQIUSHUI/ax-dsl-kernels](https://github.com/ZHEQIUSHUI/ax-dsl-kernels)（`models/babelfish_30b_a3b/`，commit `5f8f2fc`）
- **推理框架**：`llama.cpp`（`ggml-axera`，commit `ff1492834`）
- **许可证**：衍生权重与示例遵循原模型 [Apache License 2.0](LICENSE)（详见 `LICENSE` 与 `NOTICE`）。
