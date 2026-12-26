---
kind: translation
source_id: jax-deepseek
source_card: _sources/jax-deepseek.md
title: "DeepSeek V3 в 190 строках чистого JAX"
original_title: "DeepSeek V3 in 190 lines of pure JAX"
date: '2026-11-14'
added: '2026-12-26'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/jax-deepseek/jax-deepseek.original.md
original_sha256: 0419f04e2aca4194e50156336e0c7b8008baf9a0fa0fdeffa93c231399fd28d8
sources:
  - https://vaibhaav.in/writing/deepseek-v3-jax/
tags: [source, community, training, architecture]
translator: claude
---

# DeepSeek V3 в 190 строках чистого JAX

[Оригинал](jax-deepseek.original.md) · [Источник](../../../_sources/jax-deepseek.md)

> Примечание переводчика: переведён текст целиком. Команды и код оставлены без изменений.

Vaibhaav Tiwari.

На этот текст ушла целая вечность: от попыток разобраться в архитектуре у маркерной доски до просьбы к языковой модели сделать полностью рабочую 3D-модель, чтобы уловить все тонкости.

Идея пришла из нескольких мест: сначала было [видео Welch Labs об MLA](https://www.youtube.com/watch?v=0VLAoVGf_74), потом статья [saurabh](https://x.com/saurabhtwq) о том, как написать [Llama3 в 100 строках на чистом JAX](https://saurabhalone.com/blog/llama3-jax), а ещё статья [Alessio](https://x.com/devoto_alessio): [Vision Transformer на чистом JAX](https://alessiodevoto.github.io/ViT-in-pure-JAX/)

Если вы это читаете, то, полагаю, знакомы с Python и понимаете основы архитектуры трансформеров. Если нет, не беда: постараюсь объяснять как можно яснее. И, разумеется, это не полная реализация архитектуры V3 на 671 млрд параметров, а всего лишь версия на 36,2 млн: с видеокартами у меня туго.

Пара замечаний, прежде чем нырнуть вглубь. Во-первых, модель обучена на MacBook Air M5 (24 ГБ, 10-ядерный GPU) через плагин Apple jax-metal: он подключает GPU от Apple к JAX как PJRT, подробнее об этом позже. Во-вторых, во многих местах используют [набор данных с Шекспиром](https://github.com/karpathy/char-rnn/blob/master/data/tinyshakespeare/input.txt), и мне просто из принципа захотелось чего-то другого. Поэтому в дело пошли разные книги Hammett и множество книг из [Project Gutenberg](https://www.gutenberg.org): Шерлок Холмс, Edgar Wallace, отец Браун, Anna Katharine и так далее. Собрать набор данных можно скриптом `prepare_data.py` [из репозитория](https://github.com/Vaibhaav-Tiwari/deepseek-v3-jax). Поначалу была мысль взять набор киносценариев, но добыть их законно оказалось той ещё морокой, так что выбор пал на книги. И ещё: часть рисунков, которые поясняют архитектуру, нарисована с помощью Claude Opus 5.5.

![207 книг по размеру; книги Hammett (оранжевые) повторены в обучающей части 3×](../../../_media/jax-deepseek/books-1400.webp)

207 книг по размеру; книги Hammett (оранжевые) повторены в обучающей части 3×

## Архитектура в общих чертах

В основе своей это модель, состоящая только из декодера. Вы подаёте токены -> они превращаются в векторы: каждый токен ищется в таблице эмбеддингов -> этот вектор становится остаточным потоком (residual stream): каждый слой читает из него и прибавляет к нему свой результат. Так проходит N блоков, и каждый делает одни и те же 2 шага -> внимание + FFN -> оба шага читают нормализованную копию остаточного потока и прибавляют к нему свой выход. И наконец, выходная голова превращает вектор в оценку для каждого слова из словаря.

![Модель целиком: 36,2 млн параметров, 13,6 млн используются на каждый токен](../../../_media/jax-deepseek/01-whole-model-clean-1800.webp)

Модель целиком: 36,2 млн параметров, 13,6 млн используются на каждый токен

А теперь то, над чем наконец приходится задуматься: места, где V3 предложила новое.

1) Multi-head Latent Attention (многоголовое латентное внимание, MLA). Очень советую всем посмотреть [видео Welch Labs](https://www.youtube.com/watch?v=0VLAoVGf_74): оно просто великолепно. Итак, при генерации модель кеширует ключи и значения всех прошлых токенов (KV-кеш), и нетрудно сообразить, что при длинном контексте этот кеш съедает очень много памяти (да, той самой, которой, [по словам Sam Altman](https://www.tomshardware.com/tech-industry/data-centers/openai-ceo-says-its-quite-terrible-for-your-pc-to-have-ram-sam-altman-says-data-centers-offer-better-utilization), место в дата-центрах, а не у частных лиц, ха-ха). MLA сжимает каждый токен в один небольшой латентный вектор и кеширует только его. K и V для каждой головы восстанавливаются из него, когда понадобятся.

2) DeepSeekMOE. Тут название говорит само за себя: одна большая FFN превращается во множество маленьких. Маршрутизатор просто оценивает каждого эксперта для каждого токена и отправляет токен к k лучшим. Поэтому и пишут, что в исходной V3 насчитывается 671 млрд параметров, но на каждый токен она использует только 37 млрд.

3) Балансировка без вспомогательной функции потерь. Здесь тоже есть тонкость. Если на какое-то время оставить маршрутизатор без присмотра, он начинает лениться: отдаёт нескольким экспертам больше токенов, те становятся лучше, а остальные простаивают. И тут V3 превращается в чёртова Робин Гуда: после каждого шага перегруженным экспертам смещение чуть понижают, а недогруженным повышают.

4) Multi Token Prediction (предсказание нескольких токенов, MTP). Обычно мы предсказываем только следующий токен, а здесь ещё и тот, что идёт за ним: это подталкивает модель немного планировать вперёд.

Остальные отличия (у исходной модели 671 млрд/37 млрд параметров, а у моей реализации 36,2 млн/13,6 млн; у исходной размерность 7168, а у нас 384 и так далее) разберём по ходу самой реализации. Если хочется глубины, загляните в [технический отчёт DeepSeek V3](https://arxiv.org/abs/2412.19437).

## Приступим

Чем мне понравился JAX (точнее, почему с ним чувствуешь себя круто)? Он похож на numpy, но не выполняется строка за строкой. Если обернуть функцию в `jax.jit`, он компилирует её на месте. jit — это just in time, «точно в срок». К тому же JAX, в общем-то, всё равно, где работает программа: на GPU, TPU или CPU. Ему нужен только бэкенд, который умеет компилировать и запускать программы XLA для этого чипа.

«Программа XLA» — это ваша функция на Python, переписанная в простой список операций над массивами, из которого весь Python убран.

Модель, как уже сказано, работает на GPU мака, и всё благодаря плагину Apple jax-metal, это плагин PJRT. Он переводит программы XLA в Metal, программный интерфейс Apple для GPU, и запускает их на GPU мака. Подвох в том, что он работает только с `jax==0.4.34`: Apple давно не обновляла jax-metal, и с более новыми версиями JAX он ломается.

```
uv venv -p 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python smoke_metal.py
```

![Python → XLA → jax-metal → GPU чипа M5](../../../_media/jax-deepseek/11-jax-on-mac-clean-1800.webp)

Python → XLA → jax-metal → GPU чипа M5

Кроме того, умножение матриц в bf16 здесь идёт примерно в 4 раза быстрее, чем в f32. Подробнее об этом — в разделе об обучении

![smoke_metal.py работает на M5](../../../_media/jax-deepseek/smoke-metal-1800.webp)

smoke_metal.py работает на M5

### Конфигурация

Выше уже говорилось, что у настоящей V3 было 671 млрд/37 млрд параметров, а у этой модели 36,2 млн/13,6 млн. Есть и другие различия: у оригинала был 61 слой (3+58), а у нас 6 слоёв (1+5); у оригинала было 128 голов, а у меня 6… Знаете что? Лучше я вставлю сравнительную таблицу.

|  | DeepSeek V3 | Наша модель |
| --- | --- | --- |
| параметры (всего / активно на токен) | 671 млрд / 37 млрд | 36,2 млн / 13,6 млн |
| слои (плотные + MoE) | 61 (3 + 58) | 6 (1 + 5) |
| d_model | 7168 | 384 |
| головы внимания | 128 | 6 |
| MLA: ранг запроса / латентного KV | 1536 / 512 | 192 / 128 |
| размерности на голову (без RoPE / с RoPE / v) | 128 / 64 / 128 | 32 / 16 / 32 |
| эксперты | 1 общий + 256 маршрутизируемых, top-8 | 1 общий + 16 маршрутизируемых, top-4 |
| скрытый размер эксперта | 2048 | 256 |
| словарь | ~129K | 8192 |
| контекст | 4K (расширен до 128K) | 256 |

В целом, если смотреть с этой стороны, моя модель — это 1/18500 от V3

```
from dataclasses import dataclass
import jax, jax.numpy as jnp
import optax

@dataclass(frozen=True)
class Config:
    vocab: int = 8192
    d_model: int = 384
    n_layers: int = 6
    n_dense: int = 1           # first layers use a dense FFN instead of MoE
    n_heads: int = 6
    q_rank: int = 192          # MLA: low-rank query compression
    kv_rank: int = 128         # MLA: low-rank joint key/value compression (this is what gets cached)
    d_nope: int = 32           # per-head query/key dims without RoPE
    d_rope: int = 16           # per-head query/key dims with RoPE (key part shared across heads)
    d_v: int = 32              # per-head value dim
    d_ff: int = 1024           # dense FFN hidden size
    n_shared: int = 1          # MoE: always-on shared experts
    n_routed: int = 16         # MoE: routed experts
    top_k: int = 4             # MoE: routed experts per token
    d_expert: int = 256        # MoE: hidden size of each expert
    route_scale: float = 1.0   # MoE: scale on the normalized gate weights
    gamma: float = 1e-3        # bias update speed for aux-loss-free balancing
    alpha_seq: float = 1e-4    # weight of the complementary sequence-wise balance loss
    n_mtp: int = 1             # multi-token prediction depth
    mtp_lambda: float = 0.3    # weight of the MTP loss
    seq_len: int = 256
    batch: int = 32
    rope_theta: float = 10000.0
    init_std: float = 0.02
    dtype: str = "bfloat16"    # compute dtype; weights and optimizer state stay float32

SMALL = Config(n_layers=4, n_routed=8, top_k=2, seq_len=128, batch=16)
TINY = Config(vocab=64, d_model=32, n_layers=2, n_heads=2, q_rank=16, kv_rank=8, d_nope=8, d_rope=4, d_v=8,
              d_ff=64, n_routed=4, top_k=2, d_expert=16, seq_len=16, batch=2, dtype="float32")   # tests
```

### Инициализация весов

В чистом JAX нет ни nn.Module, ни классов слоёв: все веса модели — это один вложенный словарь массивов. Об этом уже сказано в статьях Saurabh и Alessio.

Отмечу пару вещей. Во-первых, в JAX нет глобального начального значения генератора случайных чисел (seed): вместо него вы передаёте `key` и вызываете `jax.random.split` для каждого веса. Во-вторых, каждую матрицу весов мы укладываем стопкой для всех 16 экспертов в один трёхмерный (3D) блок `[16, 384, 256]`, чтобы GPU мог обработать их все одним вызовом. Кроме того, на маршрутизируемых экспертов приходится около 23,6 млн из 36,2 млн параметров. Это примерно 2/3 модели, и для каждого отдельного токена большая их часть простаивает.

```
def normal(key, shape, std):
    return jax.random.normal(key, shape) * std

def init_swiglu(cfg, key, hidden):
    k1, k2, k3 = jax.random.split(key, 3)
    d, s = cfg.d_model, cfg.init_std
    return {"w1": normal(k1, (d, hidden), s), "w3": normal(k2, (d, hidden), s), "w2": normal(k3, (hidden, d), s)}

def init_mla(cfg, key):
    k = jax.random.split(key, 5)
    d, H, s = cfg.d_model, cfg.n_heads, cfg.init_std
    return {"wq_a": normal(k[0], (d, cfg.q_rank), s), "q_norm": jnp.ones(cfg.q_rank),
            "wq_b": normal(k[1], (cfg.q_rank, H * (cfg.d_nope + cfg.d_rope)), s),
            "wkv_a": normal(k[2], (d, cfg.kv_rank + cfg.d_rope), s), "kv_norm": jnp.ones(cfg.kv_rank),
            "wkv_b": normal(k[3], (cfg.kv_rank, H * (cfg.d_nope + cfg.d_v)), s),
            "wo": normal(k[4], (H * cfg.d_v, d), s)}

def init_moe(cfg, key):
    k = jax.random.split(key, 5)
    d, E, h, s = cfg.d_model, cfg.n_routed, cfg.d_expert, cfg.init_std
    return {"router": normal(k[0], (d, E), s), "shared": init_swiglu(cfg, k[1], cfg.n_shared * h),
            "experts": {"w1": normal(k[2], (E, d, h), s), "w3": normal(k[3], (E, d, h), s),
                        "w2": normal(k[4], (E, h, d), s)}}

def init_block(cfg, key, moe):
    k1, k2 = jax.random.split(key)
    ffn = {"moe": init_moe(cfg, k2)} if moe else {"ffn": init_swiglu(cfg, k2, cfg.d_ff)}
    return {"norm_attn": jnp.ones(cfg.d_model), "attn": init_mla(cfg, k1), "norm_ffn": jnp.ones(cfg.d_model), **ffn}

def init_params(cfg, key):
    ke, kh, kl, km = jax.random.split(key, 4)
    d = cfg.d_model
    layers = [init_block(cfg, k, moe=i >= cfg.n_dense) for i, k in enumerate(jax.random.split(kl, cfg.n_layers))]
    mtp = [{"norm_h": jnp.ones(d), "norm_e": jnp.ones(d), "proj": normal(k1, (2 * d, d), cfg.init_std),
            "block": init_block(cfg, k2, moe=False)}
           for k1, k2 in (jax.random.split(k) for k in jax.random.split(km, cfg.n_mtp))]
    return {"embed": normal(ke, (cfg.vocab, d), cfg.init_std), "head": normal(kh, (d, cfg.vocab), cfg.init_std),
            "norm_f": jnp.ones(d), "layers": layers, "mtp": mtp}

def n_params(params):
    return sum(x.size for x in jax.tree.leaves(params))
```

### Токенизация + BPE

Раз уж вы дочитали до этого места, надеюсь, зачем нужна токенизация, мы уже знаем. Модель видит только числа, поэтому текст сначала нужно превратить в id. Но дать по 1 id на символ нельзя: последовательности станут очень длинными. Дать по 1 id на слово тоже нельзя, хотя последовательности и стали бы короче: слов в языке слишком много, чтобы у каждого был свой id, а на незнакомых словах модель, скорее всего, выдавала бы `<unknown>`. Поэтому мы используем [кодирование пар байтов (byte pair encoding, BPE)](https://youtu.be/HEikzVL-lZU): частые слова получают один id, а редкие разбиваются на куски поменьше. Например, в моём наборе данных `fog`, `Holmes`, `cigarette` (вместе с пробелом перед ними) получают по одному id, а `unbelievably` разбивается на `un | b | elie | v | ably`.

```
tok = Tokenizer(models.BPE())
tok.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
tok.decoder = decoders.ByteLevel()
tok.train_from_iterator(train, trainers.BpeTrainer(vocab_size=VOCAB, special_tokens=[DOC],
                                                   initial_alphabet=pre_tokenizers.ByteLevel.alphabet()))
tok.save(str(DATA / "tokenizer.json"))

for name, docs in [("train", train), ("val", val)]:
    ids = [[0] + e.ids for e in tok.encode_batch(docs)]
    arr = np.concatenate(ids).astype(np.uint16)
    assert arr.max() < 65536 and tok.token_to_id(DOC) == 0
    arr.tofile(DATA / f"{name}.bin")
```

![От 207 книг к обучающим батчам](../../../_media/jax-deepseek/02-data-pipeline-clean-1800.webp)

От 207 книг к обучающим батчам

### Эмбеддинги и остаточный поток

Итак, теперь у модели каждому слову назначено число. Но само по себе число ничего не говорит о слове, поэтому мы держим таблицу из 8192 строк, по одной на токен, и в каждой строке — список из 384 чисел. По сути мы создаём справочную таблицу. Все эти числа и есть описание слова. Вначале они случайны, но обучение понемногу их подстраивает, и у похожих слов числа в итоге оказываются похожими.

Эти 384 числа токен несёт с собой через всю модель, а в ней, как сказано выше, 6 блоков, которые выполняют внимание и FFN.

![Один блок: прочитать нормализованную копию, прибавить результат обратно](../../../_media/jax-deepseek/03-block-clean-1800.webp)

Один блок: прочитать нормализованную копию, прибавить результат обратно

В слое внимания `x` нормализуется по RMS, затем каждый токен оглядывается на токены перед ним -> решает, какие из них важнее всего, и забирает из них информацию. В результате получается вектор того же размера, что и `x`, и он прибавляется к `x`

А в FFN обновлённый `x` снова нормализуется и проходит через FFN вида [SwiGLU](https://youtu.be/2FaI2Fen1mQ) (в слоях 1–5 эта FFN заменена на MoE, об этом позже) -> FFN обрабатывает каждую позицию отдельно, так что токены между собой не смешиваются, а выход `f` снова прибавляется к `x`: `x = x + f`

```
def block(p, bias, x, cos, sin, cfg, cache=None, pos=0):
    a, cache = mla(p["attn"], rms_norm(x, p["norm_attn"]), cos, sin, cfg, cache, pos)
    x = x + a
    h = rms_norm(x, p["norm_ffn"])
    f, aux = moe(p["moe"], bias, h, cfg) if "moe" in p else (swiglu(p["ffn"], h), None)
    return x + f, aux, cache

def forward(params, biases, tokens, cfg, caches=None, pos=0):
    cos, sin = rope(cfg, pos + jnp.arange(tokens.shape[1]))
    x, auxes, new_caches = params["embed"][tokens], [], []                # [B,T,d]
    for i, p in enumerate(params["layers"]):
        bias = biases[i - cfg.n_dense] if i >= cfg.n_dense else None     # one bias vector per MoE layer
        x, aux, c = block(p, bias, x, cos, sin, cfg, None if caches is None else caches[i], pos)
        new_caches.append(c)
        if aux is not None: auxes.append(aux)
    logits = rms_norm(x, params["norm_f"]) @ params["head"]               # [B,T,V]
    aux = {"load": jnp.stack([a["load"] for a in auxes]), "seq_loss": sum(a["seq_loss"] for a in auxes)}
    return logits, x, aux, new_caches
```

### RMS Norm

Числа, которые проходят через модель вместе с токеном, могут стать огромными или совсем крошечными, и это, конечно, скажется на результате. Поэтому прямо перед слоем внимания и перед FFN токен проходит [нормализацию по среднеквадратичному значению (RMSNorm)](https://arxiv.org/abs/1910.07467): она приводит его к стандартному масштабу.

$$\mathrm{RMSNorm}(x) = \frac{x}{\sqrt{\frac{1}{d}\sum_{i=1}^{d} x_i^2 + \epsilon}} \odot w$$

```
def rms_norm(x, w, eps=1e-6):
    return x * jax.lax.rsqrt(jnp.mean(x * x, -1, keepdims=True) + eps) * w
```

### RoPE

Мы знаем, что внимание сравнивает токены, перемножая их векторы. Но это скалярное произведение не знает, где именно в предложении стоит каждый токен. Эту проблему решают [вращательные позиционные эмбеддинги (Rotary Positional Embeddings, RoPE)](https://youtu.be/jlGf2qieSk0): вектор поворачивается на угол, который зависит от позиции токена. Например, если `fog` и `came` стоят на расстоянии 1 друг от друга, они будут выглядеть одинаково и на позициях 4 и 5, и на позициях 101 и 102. То есть результат сравнения двух векторов зависит только от того, насколько далеко они друг от друга. Отличие V3 в том, что она поворачивает только 16 размерностей Q/K каждой головы, остальные 32 не поворачиваются, а повёрнутая часть ключа — это один вектор, общий для всех 6 голов.

![16 из 48 чисел запроса и ключа каждой головы поворачиваются в зависимости от позиции](../../../_media/jax-deepseek/04-rope-clean-1800.webp)

16 из 48 чисел запроса и ключа каждой головы поворачиваются в зависимости от позиции

$$\theta_i = 10000^{-2i/d}, \qquad \begin{pmatrix}x_1'\\x_2'\end{pmatrix} = \begin{pmatrix}\cos m\theta_i & -\sin m\theta_i\\ \sin m\theta_i & \cos m\theta_i\end{pmatrix}\begin{pmatrix}x_1\\x_2\end{pmatrix}$$

```
def rope(cfg, positions):
    freqs = cfg.rope_theta ** -(jnp.arange(0, cfg.d_rope, 2) / cfg.d_rope)    # [d_rope/2]
    angles = positions[:, None] * freqs[None, :]                               # [T, d_rope/2]
    return jnp.cos(angles), jnp.sin(angles)

def apply_rope(x, cos, sin):
    cos, sin = (a.reshape(a.shape[0], *[1] * (x.ndim - 3), a.shape[1]) for a in (cos, sin))
    x1, x2 = jnp.split(x, 2, axis=-1)
    return jnp.concatenate([x1 * cos - x2 * sin, x1 * sin + x2 * cos], -1)
```

## Что нового придумала DeepSeek

### Многоголовое латентное внимание (MLA)

Здесь мы входим в воды V3. Вы наверняка видели, как устроено обычное [внимание](https://arxiv.org/abs/1706.03762). Каждый токен создаёт запрос, ключ и значение для каждой головы. Это великолепная идея, и она прекрасно работала. Проблема в том, что при генерации такая модель кеширует K и V всех прошлых токенов для каждой головы и каждого слоя -> и, когда вы увеличите контекстное окно, это станет очень болезненным.

V3 поступает иначе: вместо полных K и V она кеширует только небольшую сводку `c` каждого токена, а потом восстанавливает из неё KV, когда нужно. Именно поэтому RoPE не может поворачивать ключи целиком: сводку повернуть нельзя.

Кеш на токен на слой: 480 → 144 числа у нас, 40 960 → 576 у настоящей V3. При контексте 128K, 61 слое и bf16 это ~655 ГБ против ~9 ГБ.

![Один токен проходит через MLA: кешируются только c и общий ключ RoPE](../../../_media/jax-deepseek/05-mla-clean-1800.webp)

Один токен проходит через MLA: кешируются только c и общий ключ RoPE

```
def init_cache(cfg, B, n_layers):
    # MLA caches only the compressed latent c and the shared RoPE key, not per-head K and V
    return [{"c": jnp.zeros((B, cfg.seq_len, cfg.kv_rank)), "kr": jnp.zeros((B, cfg.seq_len, cfg.d_rope))}
            for _ in range(n_layers)]

def mla(p, x, cos, sin, cfg, cache=None, pos=0):
    B, T, _ = x.shape
    H, dn, dr, dv = cfg.n_heads, cfg.d_nope, cfg.d_rope, cfg.d_v
    # queries: d -> q_rank latent -> H heads of (nope | rope)
    q = (rms_norm(x @ p["wq_a"], p["q_norm"]) @ p["wq_b"]).reshape(B, T, H, dn + dr)   # [B,T,H,dn+dr]
    q_nope, q_rope = q[..., :dn], apply_rope(q[..., dn:], cos, sin)
    # keys/values: d -> kv_rank latent c (cached) + one RoPE key shared by all heads (cached)
    kv_a = x @ p["wkv_a"]                                                               # [B,T,kv_rank+dr]
    c, kr = rms_norm(kv_a[..., :cfg.kv_rank], p["kv_norm"]), apply_rope(kv_a[..., cfg.kv_rank:], cos, sin)
    if cache is not None:                                    # write this chunk at pos, attend over the cache
        cache = {"c": jax.lax.dynamic_update_slice(cache["c"], c, (0, pos, 0)),
                 "kr": jax.lax.dynamic_update_slice(cache["kr"], kr, (0, pos, 0))}
        c, kr = cache["c"], cache["kr"]                                                 # [B,S,kv_rank], [B,S,dr]
    S = c.shape[1]
    kv = (c @ p["wkv_b"]).reshape(B, S, H, dn + dv)          # decompress latent into per-head K_nope and V
    k_nope, v = kv[..., :dn], kv[..., dn:]                                              # [B,S,H,dn], [B,S,H,dv]
    # every head sees the same RoPE key; score = content (nope) part + position (rope) part
    q = jnp.concatenate([q_nope, q_rope], -1)                                           # [B,T,H,dn+dr]
    k = jnp.concatenate([k_nope, jnp.broadcast_to(kr[:, :, None], (B, S, H, dr))], -1)  # [B,S,H,dn+dr]
    scores = jnp.einsum("bthd,bshd->bhts", q, k) / jnp.sqrt(dn + dr)                    # [B,H,T,S]
    causal = jnp.arange(S)[None, :] <= (pos + jnp.arange(T))[:, None]                   # [T,S]
    attn = jax.nn.softmax(jnp.where(causal, scores, -jnp.inf).astype(jnp.float32), -1).astype(x.dtype)
    out = jnp.einsum("bhts,bshd->bthd", attn, v).reshape(B, T, H * dv)                  # [B,T,H*dv]
    return out @ p["wo"], cache
```

### Смесь экспертов (MoE)

Обычная FFN — это одна большая сеть, через которую проходит каждый токен. MoE заменяет её множеством маленьких сетей-экспертов + маршрутизатором. Маршрутизатор смотрит на каждый токен, выставляет оценки 16 экспертам и направляет токен к k лучшим, в нашем случае к 4, а выход для токена — это взвешенная смесь этих 4. Сверх того, 1 общий эксперт видит каждый токен и берёт на себя общие вещи, чтобы маршрутизируемые эксперты могли специализироваться.

![16 оценок маршрутизатора для одного токена; выбраны 4 лучшие](../../../_media/jax-deepseek/router-scores-1400.webp)

16 оценок маршрутизатора для одного токена; выбраны 4 лучшие

$$s_i = \sigma(x \cdot e_i), \qquad g_i = \frac{s_i}{\sum_{j \in \text{top-}k} s_j}, \qquad y = \mathrm{FFN}_{\text{shared}}(x) + \sum_{i \in \text{top-}k} g_i \,\mathrm{FFN}_i(x)$$

```
def swiglu(p, x):
    return (jax.nn.silu(x @ p["w1"]) * (x @ p["w3"])) @ p["w2"]            # [.., d] -> [.., h] -> [.., d]

def route(w_router, bias, x, cfg):
    scores = jax.nn.sigmoid(x.astype(jnp.float32) @ w_router.astype(jnp.float32))   # [N,E] affinity, in f32
    _, idx = jax.lax.top_k(scores + jax.lax.stop_gradient(bias), cfg.top_k)   # bias decides WHO is picked...
    picked = jax.nn.one_hot(idx, cfg.n_routed).sum(-2) > 0              # [N,E]
    gated = jnp.where(picked, scores, 0.0)                              # ...but gate values use raw scores
    return (gated / gated.sum(-1, keepdims=True) * cfg.route_scale).astype(x.dtype), scores

def moe(p, bias, x, cfg):
    B, T, d = x.shape
    xf = x.reshape(B * T, d)
    gates, scores = route(p["router"], bias, xf, cfg)                   # [N,E], [N,E]
    w = p["experts"]   # every expert runs on every token; unpicked experts get gate 0 (see post)
    h = jax.nn.silu(jnp.einsum("nd,edh->neh", xf, w["w1"])) * jnp.einsum("nd,edh->neh", xf, w["w3"])
    routed = jnp.einsum("ne,ned->nd", gates, jnp.einsum("neh,ehd->ned", h, w["w2"]))   # [N,d]
    out = routed + swiglu(p["shared"], xf)
    load = (gates > 0).mean(0) / cfg.top_k                              # [E] share of routed slots
    seq = seq_balance_loss(scores.reshape(B, T, -1), (gates > 0).reshape(B, T, -1), cfg)
    return out.reshape(B, T, d), {"load": load, "seq_loss": seq}
```

### Балансировка

Как уже говорилось, если маршрутизатор на какое-то время предоставить самому себе, он начинает лениться. Может случиться, что несколько экспертов рано получили хорошие оценки. Естественно, к ним пойдёт больше токенов, их оценки станут ещё выше, токенов придёт ещё больше и так далее, а остальные будут голодать. Обычное решение — добавить вспомогательную функцию потерь, которая штрафует за неравномерную маршрутизацию, но это может ухудшить предсказание следующего слова.

В V3 такого слагаемого в функции потерь нет. Вместо него у каждого эксперта есть число-смещение: после каждого шага обучения перегруженным экспертам смещение понижают на `0.001`, а недогруженным повышают. Плюс для подстраховки есть ещё одна функция потерь: она не даёт отдельной последовательности целиком навалиться на нескольких экспертов.

![Доля токенов на эксперта со смещением и без него](../../../_media/jax-deepseek/expert-load-final-1400.webp)

Доля токенов на эксперта со смещением и без него

$$b_i \leftarrow b_i + \gamma \cdot \mathrm{sign}(\bar{c} - c_i), \qquad \text{pick} = \text{top-}k(s_i + b_i), \quad \text{gate uses } s_i \text{ only}$$

```
def seq_balance_loss(scores, picked, cfg):
    # DeepSeek's tiny complementary loss: discourage any single sequence from piling onto few experts
    E, K, T = cfg.n_routed, cfg.top_k, scores.shape[1]
    f = picked.sum(1) * E / (K * T)                                     # [B,E] load, 1.0 = perfectly even
    P = (scores / scores.sum(-1, keepdims=True)).mean(1)                # [B,E] mean normalized affinity
    return cfg.alpha_seq * (f * P).sum(-1).mean()

def update_bias(biases, loads, gamma):
    # aux-loss-free balancing: after each step, nudge overloaded experts down and underloaded ones up
    return biases + gamma * jnp.sign(loads.mean(-1, keepdims=True) - loads)
```

### Функция потерь + MTP

Понять функцию потерь довольно просто -> если слово, которого модель ещё не видела, получило высокую вероятность, потери меньше, и наоборот. Обучаем мы модель так, чтобы она подстраивала веса и потери становились меньше.

Обычная модель учится предсказывать только следующий токен. V3 добавляет небольшой модуль, который позволяет модели угадывать ещё и токен после него, и это помогает ей немного планировать вперёд. Работает это так:

- берём последнее скрытое состояние модели в позиции `i`: оно уже знает всё вплоть до токена `i`
- берём эмбеддинг настоящего следующего токена, то есть `i+1`
- нормализуем оба, соединяем и сжимаем 768 (384*2) обратно до 384
- пропускаем это через один плотный блок трансформера
- и затем той же головой, что и у основной модели, предсказываем следующий токен `i+2`

![Модуль MTP предсказывает токен, который идёт после следующего](../../../_media/jax-deepseek/08-mtp-clean-1800.webp)

Модуль MTP предсказывает токен, который идёт после следующего

Отсюда полная функция потерь (последнее слагаемое — крошечная добавка за балансировку внутри последовательности, о которой шла речь выше):
`loss = main + .3 * mtp + tiny sequence balance loss (we discussed earlier)`

$$\mathcal{L} = \mathcal{L}_{\text{main}} + \lambda\,\mathcal{L}_{\text{MTP}} + \alpha\,\mathcal{L}_{\text{seq}}, \qquad \mathcal{L}_{\text{CE}} = -\frac{1}{T}\sum_t \log p(x_{t+1})$$

```
def cross_entropy(logits, targets):
    logp = jax.nn.log_softmax(logits.astype(jnp.float32), -1)
    return -jnp.take_along_axis(logp, targets[..., None], -1).mean()

def loss_fn(params, biases, tokens, cfg):
    # tokens: [B, T + 1 + n_mtp]. Main model predicts t+1; MTP module k predicts t+1+k.
    T = tokens.shape[1] - 1 - cfg.n_mtp
    logits, h, aux, _ = forward(params, biases, tokens[:, :T], cfg)
    main = cross_entropy(logits, tokens[:, 1:T + 1])
    cos, sin = rope(cfg, jnp.arange(T))
    mtp = 0.0
    for k, m in enumerate(params["mtp"], start=1):
        # combine depth k-1's hidden state at i with the embedding of token i+k, then one more block
        e = params["embed"][tokens[:, k:T + k]]                           # shared embedding
        h = jnp.concatenate([rms_norm(h, m["norm_h"]), rms_norm(e, m["norm_e"])], -1) @ m["proj"]   # [B,T,d]
        h, _, _ = block(m["block"], None, h, cos, sin, cfg)
        mtp += cross_entropy(rms_norm(h, params["norm_f"]) @ params["head"], tokens[:, k + 1:T + k + 1])  # shared head
    mtp = mtp / cfg.n_mtp
    loss = main + cfg.mtp_lambda * mtp + aux["seq_loss"]
    return loss, {"loss": loss, "main": main, "mtp": mtp, "seq": aux["seq_loss"], "load": aux["load"]}
```

## Обучение

Наконец-то обучаем!!!
Разберу только один шаг обучения, а вы представьте, что он повторяется 12 000 раз

1. Один батч содержит 32 куска по 256 токенов
2. Модель выполняет проход, и мы получаем значение функции потерь (loss)
3. С помощью `jax.value_and_grad` смотрим, как должен измениться каждый вес, чтобы свести потери к минимуму
4. Обновляем веса оптимизатором AdamW
5. И наконец, обновляем смещения экспертов, чтобы выровнять нагрузку

![Один шаг обучения: 8192 токена, ~0,7 с](../../../_media/jax-deepseek/09-training-step-clean-1800.webp)

Один шаг обучения: 8192 токена, ~0,7 с

Как хорошо объяснено в других статьях ([Saurabh](https://saurabhalone.com/blog/llama3-jax) и [Alessio](https://alessiodevoto.github.io/ViT-in-pure-JAX/)), благодаря декоратору `@jax.jit` весь шаг один раз компилируется в единую программу XLA, а дальше она используется на каждом шаге. К тому же в JAX нет `.backward()`: градиент — это просто функция, которую вы вызываете.

Теперь о bf16, о котором шла речь гораздо раньше: веса хранятся в float32, но для прямого и обратного проходов приводятся к bf16. Так умножения матриц идут со скоростью bf16, а маленькие обновления всё равно прибавляются в float32

![Умножение матриц в bf16: 11,10 против 2,76 TFLOP/s, примерно 4x](../../../_media/jax-deepseek/matmul-1400.webp)

Умножение матриц в bf16: 11,10 против 2,76 TFLOP/s, примерно 4x

```
def make_train_step(cfg, optimizer):
    cast = lambda p: jax.tree.map(lambda a: a.astype(cfg.dtype), p)      # mixed precision: f32 master weights

    @jax.jit
    def train_step(params, opt_state, biases, batch):
        loss = lambda p: loss_fn(cast(p), biases, batch, cfg)
        (_, metrics), grads = jax.value_and_grad(loss, has_aux=True)(params)
        updates, opt_state = optimizer.update(grads, opt_state, params)
        params = optax.apply_updates(params, updates)
        return params, opt_state, update_bias(biases, metrics["load"], cfg.gamma), metrics
    return train_step
```

```
# train.py: AdamW with gradient clipping, 200 warmup steps, cosine decay to 6e-5
sched = optax.warmup_cosine_decay_schedule(0.0, 6e-4, 200, 12000, 6e-5)
opt = optax.chain(optax.clip_by_global_norm(1.0), optax.adamw(sched, b1=0.9, b2=0.95, weight_decay=0.1))
```

![Скорость обучения (learning rate) на протяжении 12 000 шагов](../../../_media/jax-deepseek/lr-1400.webp)

Скорость обучения (learning rate) на протяжении 12 000 шагов

![Токены в секунду на протяжении прогона; медиана ~10,7k](../../../_media/jax-deepseek/throughput-1400.webp)

Токены в секунду на протяжении прогона; медиана ~10,7k

## Генерация и сэмплирование

Итак, теперь модель делает только одно: вы даёте ей токены, а она оценивает каждый возможный следующий токен. Внутри этого есть обработка промпта (prefill): она прогоняет сразу весь промпт и заполняет кеш MLA значениями `c` и `kr` (общий ключ RoPE) для каждого токена промпта. И есть генерация (decode): она подаёт на вход только самый новый токен, для всего предыдущего берёт кеш и повторяет это снова и снова. Вот и всё о том, как идёт генерация.

![Один раз обработать промпт, затем выдавать по одному токену, пользуясь кешем](../../../_media/jax-deepseek/10-generation-clean-1800.webp)

Один раз обработать промпт, затем выдавать по одному токену, пользуясь кешем

Теперь о сэмплировании: мы берём `temperature=0.8`, оставляем 50 лучших токенов (top-k) и случайно выбираем среди них.

![Лучшие догадки модели после «The fog came in off the»](../../../_media/jax-deepseek/next-word-1400.webp)

Лучшие догадки модели после «The fog came in off the»

```
_forward = jax.jit(forward, static_argnames="cfg")

def sample_token(logits, key, temperature, top_k):
    if temperature == 0:
        return logits.argmax(-1)
    kth = jax.lax.top_k(logits, top_k)[0][:, -1:]                      # keep only the top_k logits
    return jax.random.categorical(key, jnp.where(logits < kth, -jnp.inf, logits) / temperature)

def generate(params, biases, prompt, n_new, cfg, key, temperature=0.8, top_k=50):
    B, P = prompt.shape
    if P + n_new > cfg.seq_len:
        raise ValueError(f"prompt ({P}) + new tokens ({n_new}) exceeds seq_len ({cfg.seq_len})")
    logits, _, _, caches = _forward(params, biases, prompt, cfg, init_cache(cfg, B, cfg.n_layers), 0)   # prefill
    out = [prompt]
    for i in range(n_new):                                              # then one token at a time
        key, sub = jax.random.split(key)
        out.append(sample_token(logits[:, -1], sub, temperature, top_k)[:, None])
        if i < n_new - 1:
            logits, _, _, caches = _forward(params, biases, out[-1], cfg, caches, P + i)
    return jnp.concatenate(out, 1)
```

## Результаты

Вот мы наконец и добрались до результатов!!!

| Данные | 207 книг, 21,7 млн обучающих токенов (книги Hammett повторены 3×); валидация — отложенная детективная проза |
| --- | --- |
| Обучение | 12 000 шагов, ~98 млн токенов (~4,5 эпохи), ~2,6 ч |
| Скорость | ~10,7k ток./с (медиана) |
| Потери на валидации | 5,02 (шаг 250) → **3,51** |
| Потери на обучении | 2,81 |
| Потери MTP на валидации | 3,68 |
| Нагрузка на экспертов, со смещением | 5,7–6,9% на эксперта, поровну — это 6,25% (шаг 2000) |
| Нагрузка на экспертов, без смещения | 0,09–18,6% на эксперта (шаг 2000) |
| Кеш MLA | 144 числа на токен на слой против 480 у обычного внимания |

![Потери на обучении и валидации на протяжении 12 000 шагов](../../../_media/jax-deepseek/loss-1400.webp)

Потери на обучении и валидации на протяжении 12 000 шагов

![Три образца для промпта «The fog came in off the» (температура 0,8, top-k 50)](../../../_media/jax-deepseek/samples-1800.webp)

Три образца для промпта «The fog came in off the» (температура 0,8, top-k 50)

Думаю, чтобы сделать модель ещё лучше, мне нужнее данные, чем дополнительные шаги: она уже начинает заучивать текст. Пишет она в духе детективной прозы, хотя цельной истории, конечно, не получается. А ещё нагрузка на экспертов сменилась с 0,09–18,6% на 5,7–6,9%, а потери при этом почти не изменились, что, собственно, DeepSeek и хотела показать.

Очень жду отзывов о том, что здесь можно сделать лучше и нет ли где ошибок ([X](https://x.com/battarchicken) / почта)! Дальше, скорее всего, займусь инференсом или механистической интерпретируемостью!

Спасибо, что дочитали до конца. Надеюсь, вам понравилось :)

# Обсуждение на Hacker News

<https://news.ycombinator.com/item?id=50497589> · 276 баллов и 30 комментариев на момент сохранения.

## Ответы автора

*Примечание архива: сохранены только ответы самого автора, по порядку. Реплики короче восьми слов опущены. Если автор отвечает на вопрос, вопрос процитирован, длинные вопросы сокращены. Имена других людей опущены.*

### 1

Мне хотелось понять, чем DeepSeek V3 отличается на самом деле, поэтому три её главные идеи воссозданы здесь с нуля на чистом JAX: многоголовое латентное внимание (Multi-head Latent Attention), смесь экспертов с балансировкой нагрузки через смещения вместо вспомогательной функции потерь и предсказание нескольких токенов. Модель занимает около 190 строк.

Это версия на 36,2 млн параметров, обученная на MacBook Air M5 (24 ГБ) через jax-metal на 207 старых детективных романах. 12 000 шагов заняли около 2,6 часа.

Полный разбор со схемами и результатами: <https://vaibhaav.in/writing/deepseek-v3-jax/>

Обученная контрольная точка и точный набор данных лежат в релизе v1.0, так что генерировать текст можно без обучения.

Если где-то есть ошибки, поправки очень приветствуются :)

### 2

> Такие посты всегда дают мотивацию разобраться, как работает инференс или то, что сделал автор.
>
> Вопрос к тем, кто лучше знает эту область: есть ли хороший план, как такое строить и как выработать интуицию? Мне привычны Java и Python, занимаюсь обычной разработкой ПО.

Обязательно начните со Stanford CS336, я даже прохожу его заново

### 3

> Спасибо за это! Уже довольно давно пытаюсь наладить локальное обучение на Fedora с ROCm, и это первый проект, который прошёл от начала до конца на моей RX 7600 XT 16 ГБ.
>
> Карта и покупалась ради того, чтобы поиграть с глубоким обучением и моделями, так что здорово получить отправную точку […]

Спасибо, Joe, это отлично. Всё, что можно было проверить без карты AMD, просмотрено и протестировано, запрос на слияние принят!

### 4

> > до просьбы к языковой модели сделать полностью рабочую 3D-модель, чтобы уловить все тонкости
>
> Обожаю такое! Да, когда систему видно, рассуждать о ней и понимать её намного проще
>
> Вот бы ко всем моделям ИИ прилагались интерактивные анимированные схемы их архитектуры
>
> > и мне просто захотелось чего-то другого […]

Это правда. Когда целью будет сравнение, постараюсь брать стандартные наборы данных. А детективный набор был просто для удовольствия :)

### 5

> А можно так же построить и обучить V4.1?

Конечно, попробовать можно! Разумеется, в малом масштабе, если GPU не хватает. Насколько я понимаю, V4 заменяет MLA гибридом двух видов сжатого внимания и меняет остаточные связи, но сохраняет смесь экспертов. Впрочем, глубоко в архитектуру я пока не погружаюсь :)

### 6

> У кого-нибудь есть версия этого на c++?

Кажется, сейчас такой нет, но можно посмотреть llama.cpp, хотя там запускают настоящие веса, а не маленькие версии, собранные с нуля, как эта!

### 7

> Я только начинаю книгу Raschka: хочу написать LLM с нуля на C++ без единой зависимости, с avx-512 на 9950x, а потом пройтись по литературе о более продвинутых вещах.
>
> Что такое Jax, я точно не знаю. Понимаю, что реализовать алгоритм не так уж страшно сложно, но 200 строк всё равно звучат впечатляюще.
>
> Если кто-то хочет поделиться советами, милости прошу.

JAX можно представлять как numpy с автоматическими градиентами и компилятором, поэтому не понадобилось ни писать обратный проход, ни лезть в вычислительные ядра.
А книга Raschka превосходна! Посмотрите ещё его вводный обзор со сравнением моделей, он потрясающий, а потом можно перейти к <https://jax-ml.github.io/scaling-book/>

### 8

> Работает ли это на машине, где есть только CPU (Intel Core Ultra 7)?

Да, конечно! Это обычный JAX, так что он работает на любом CPU. Нужно только кое-что поменять, потому что эта версия сделана под Apple Metal

### 9

> Забавная мелочь: если взять наш (zml) плагин PJRT для Metal и указать на него JAX, всё должно просто заработать

О, здорово, это для меня новость! Попробую, спасибо!
