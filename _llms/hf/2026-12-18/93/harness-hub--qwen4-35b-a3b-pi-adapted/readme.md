---
base_model: Qwen/Qwen4-35B-A3B
library_name: peft
license: apache-2.0
tags:
- trl
- grpo
- async-grpo
- lora
- agents
- harbor
- pi
- harness-adapter
- reasoning-effort
pipeline_tag: image-text-to-text
---

![](banner.png)

A LoRA adapter for [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B), made to work as the model behind
the [pi](https://github.com/earendil-works/pi) coding agent at every reasoning effort: one adapter for `low`, `high` and
`xhigh`. It was trained with reinforcement learning in TRL on all three efforts at once, with a length penalty scaled to
each effort.

> [!Note]
> Blog post: [One Qwen4 harness adapter for every reasoning level](https://huggingface.co/blog/qwen4-harness-adapters),
> on how this adapter was trained and what else we tried.

> [!Tip]
> Same accuracy, fewer tokens, at every effort. Under pi, the adapter solves as many tasks as the base model at each
> effort, within noise, and uses fewer output tokens and fewer tool calls per solved attempt in all six settings:
> 9 to 11% fewer output tokens on Terminal-Bench 2.1, 19 to 33% fewer on SWE-bench Pro.

![SWE-bench Pro (hard 51): avg@3 against output tokens per solved attempt, base model and adapter at low, high and xhigh](headline_sbp.png)

- On SWE-bench Pro (hard 51), the adapter at effort `high` uses 21% fewer output tokens than the base model at `low`,
  and matches the base model's accuracy at `high` (69.3%).
- Accuracy (avg@3) against the base model: Terminal-Bench 2.1 −4.5 / +1.4 / +1.6 points and SWE-bench Pro −1.0 / 0.0 /
  0.0 points at `low` / `high` / `xhigh`. Every 95% interval includes zero.
- Tool calls per solved attempt: 7 to 8% fewer on Terminal-Bench 2.1, 9 to 17% fewer on SWE-bench Pro.

> [!Note]
> All results are under pi 1.8.0, temperature 1.0, a 256k-token context, up to 64k output tokens per model call and a
> 100-step limit, in HF Sandboxes with internet access. Base model and adapter run under the same settings, 3 runs each,
> paired per task.

## Results

| Benchmark | Effort | avg@3: base → adapter | Difference [95% interval] | Output tokens per solved attempt | Tool calls per solved attempt | Tasks (graded / both solve) |
|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 | low | 66.9% → 62.4% | −4.5 [−10.7, +1.9] | 13.7k → 12.5k (0.91×) | 26 → 24 (0.93×) | 86 / 63 |
| Terminal-Bench 2.1 | high | 67.2% → 68.6% | +1.4 [−4.3, +6.8] | 14.3k → 12.9k (0.90×) | 27 → 24 (0.92×) | 86 / 67 |
| Terminal-Bench 2.1 | xhigh | 74.8% → 76.4% | +1.6 [−3.7, +6.8] | 37.4k → 33.4k (0.89×) | 43 → 40 (0.92×) | 86 / 71 |
| SWE-bench Pro (hard 51) | low | 66.0% → 65.0% | −1.0 [−8.5, +6.9] | 25.2k → 16.9k (0.67×) | 52 → 46 (0.87×) | 51 / 42 |
| SWE-bench Pro (hard 51) | high | 69.3% → 69.3% | ±0.0 [−7.8, +8.5] | 26.0k → 18.8k (0.72×) | 54 → 45 (0.83×) | 51 / 42 |
| SWE-bench Pro (hard 51) | xhigh | 84.3% → 84.3% | ±0.0 [−5.2, +5.2] | 47.7k → 38.7k (0.81×) | 84 → 76 (0.91×) | 51 / 45 |

- avg@3 is the mean solve rate over the 3 runs, on the tasks graded for both models. The interval is a bootstrap over
  tasks.
- Output tokens and tool calls are means over solved attempts, on the tasks both models solve at that effort. Ratios are
  ratios of means, and output tokens include reasoning.
- An interactive version of the accuracy-against-cost view, with the other runs we trained, is on
  [harness-hub/harness-adapters-figures](https://harness-hub-harness-adapters-figures.static.hf.space/pareto-anim.html).

<details>
<summary>Evaluation setup</summary>

- Harness: pi 1.8.0, reasoning effort `low`, `high` or `xhigh` (thinking on), set per request through
  `chat_template_kwargs.reasoning_effort`, temperature 1.0, 256k-token context, up to 64k output tokens per model call,
  100 agent steps per attempt.
- Serving: vLLM 0.35.0rc1.dev384 (commit `486a9b171`) with transformers 5.25.1, `--tokenizer-mode hf`, on
  `Qwen/Qwen4-35B-A3B` at revision `849378c8`. The adapter was merged into the base weights for the evaluation
  (W + (alpha / r) · B·A, in float32, cast back to BF16), the same merge as the GGUF release.
- Sandboxes: HF Sandboxes with internet access, for the base model and the adapter alike.
- Benchmarks:
  - Terminal-Bench 2.1 at commit `3e235dff`: 89 tasks (86 graded for both models), 3 attempts each, 4 h per attempt.
  - SWE-bench Pro (hard 51): the 51 hardest tasks of SWE-bench Pro, 3 attempts each, 2 h per attempt.
- Infrastructure failures (sandbox or setup failures, errors before the third model call) were run again; the few that
  never completed are left out, on both sides. Agent timeouts count as failures.

</details>

## Use with pi

### 1. Serve the adapter with vLLM

```sh
hf download harness-hub/Qwen4-35B-A3B-pi-adapted --local-dir qwen4-pi

vllm serve Qwen/Qwen4-35B-A3B --tokenizer-mode hf \
    --enable-lora --max-lora-rank 32 --lora-modules qwen4-pi=./qwen4-pi \
    --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 \
    --max-model-len 262144 \
    --default-chat-template-kwargs '{"enable_thinking": true, "reasoning_effort": "high"}'
```

Set `reasoning_effort` to `low`, `high` or `xhigh`; the adapter is the same for all three. A request can also override
it through `chat_template_kwargs`. `--tokenizer-mode hf` matters: without it, recent vLLM picks its own Qwen4 renderer,
which this adapter was not evaluated with.

For llama.cpp, a merged Q8_0 GGUF is in
[harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF](https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF).

### 2. Point pi at it

Install pi 1.8.0, the version of the evaluations (Node.js 22.19 or newer):

```sh
npm install -g --ignore-scripts @earendil-works/pi-coding-agent@1.8.0
```

Add the server to `~/.pi/agent/models.json`:

```json
{
  "providers": {
    "local": {
      "baseUrl": "http://localhost:8000/v1",
      "api": "openai-completions",
      "apiKey": "dummy",
      "models": [{ "id": "qwen4-pi", "contextWindow": 262144, "maxTokens": 65536, "reasoning": true }]
    }
  }
}
```

```sh
pi --provider local --model qwen4-pi --print "Find out why the tests in tests/test_parser.py fail and fix the bug."
```

`"api": "openai-completions"` matters: without it pi uses the Responses API, which this adapter was not trained or
evaluated with.

## Merge the adapter into the base model

```python
import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

base = AutoModelForCausalLM.from_pretrained("Qwen/Qwen4-35B-A3B", dtype=torch.bfloat16, device_map="cpu")
model = PeftModel.from_pretrained(base, "harness-hub/Qwen4-35B-A3B-pi-adapted").merge_and_unload()
model.save_pretrained("Qwen4-35B-A3B-pi-adapted-merged")
AutoTokenizer.from_pretrained("Qwen/Qwen4-35B-A3B", subfolder="tokenizer-compat").save_pretrained("Qwen4-35B-A3B-pi-adapted-merged")
```

## Training

One run, trained on all three reasoning efforts at once. Every task appears once per effort, each GRPO step mixes the
three efforts, and the loss is the average of one GRPO loss per effort, so that no effort dominates the update. This
adapter is step 140 of 150.

| | |
|---|---|
| Method | [AsyncGRPO](https://huggingface.co/docs/trl/main/en/async_grpo_trainer) (TRL main), LoRA, one loss per effort averaged (each effort's weight capped at 3) |
| Environment | [Harbor](https://github.com/laude-institute/harbor) tasks, rollouts in HF Sandboxes |
| Harness | pi 1.8.0, reasoning effort `low`, `high` and `xhigh`, temperature 1.0 |
| Tasks | 447 tasks from the `hard` subset of [UltraTerminal](https://huggingface.co/datasets/harness-hub/UltraTerminal), each at the three efforts |
| Reward | The task's verifier result (0 or 1). Solved rollouts get a length penalty, 0.2 × min(1, output tokens / L), with L = 8k / 16k / 32k tokens for `low` / `high` / `xhigh`, and a tool-efficiency bonus, 0.2 × max(0, 1 − tool calls / 30) |
| Advantages | GRPO, normalised by the group's standard deviation |
| Learning rate | 2e-5, constant |
| LoRA | r = 32, alpha = 64, dropout 0, on `q_proj`, `k_proj`, `v_proj`, `o_proj` of the 10 full-attention layers; experts, linear-attention layers and vision tower frozen |
| Batch | gradient accumulation 22 (tree-packed rows of up to 65,536 tokens) |
| Hardware | 4× NVIDIA B300 on one node: vLLM on 2, the trainer on 2 |

We evaluated steps 100, 120, 140 and 150 against the base model. Step 120 lost 12.8 points on average over the six
settings, step 150 lost 7.8 points at `low` on SWE-bench Pro, and step 140 kept the base model's accuracy while
still using fewer output tokens at every effort.

## Links

- Blog post (coming soon): [One Qwen4 harness adapter for every reasoning level](https://huggingface.co/blog/qwen4-harness-adapters)
- Base model: [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- GGUF: [harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF](https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF)
- Previous version (one soup of two `high`-effort checkpoints): [harness-hub/Qwen4-35B-A3B-pi-adapted-deprecated](https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-deprecated)
- Trainer: [TRL AsyncGRPO](https://huggingface.co/docs/trl/main/en/async_grpo_trainer)
- Harness: [pi](https://github.com/earendil-works/pi)
