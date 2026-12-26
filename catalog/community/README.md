---
kind: index
title: 'Проекты сообщества: каталог находок'
added: '2026-12-26'
sources:
- https://news.ycombinator.com/
tags: [catalog, community]
---

# Проекты сообщества: каталог находок

[Книга](../../README.md) · [Раздел](../../topics/07.md) · [Издатели и авторы](../../publishers/README.md)

Здесь 44 проектов с 18 сентября по 23 декабря 2026 года, о которых в книге нет разбора. Их сделали одиночки, маленькие команды и любители. Самые интересные [разобраны подробно](../../topics/07.md).

**Как читать.** Описание составлено по словам авторов на Hacker News и по названию записи. Код мы не запускали и заявленные числа не проверяли. Дата — это день обсуждения, а не выпуска. Баллы показывают интерес читателей на 26 декабря, но не качество.

**Перед запуском.** Прочитайте лицензию и список разрешений. Не давайте чужой программе доступ к почте, переписке и ключам, пока не поняли, что она с ними делает.

## Модели на домашней технике

| Дата | Проект | Что это | Баллы |
| --- | --- | --- | ---: |
| 2026-09-28 | [Кластер ESP32-S3](https://github.com/Low-Zi-Hong/ESP32s3-LLM-Cluster) | Языковая модель BitNet с весами по 1,58 бита на нескольких дешёвых микроконтроллерах. | 150 |
| 2026-10-04 | [Strata](https://github.com/Niko1221/Strata) | Qwen 3.8 Flash Next на 125 млрд параметров на одной RTX 4090. Автор записи получил 124 токена в секунду при 128 ГБ оперативной памяти. | [940](https://news.ycombinator.com/item?id=49953495) |
| 2026-10-12 | [Janas](https://github.com/prabanta-dev/janas) | Модели больше оперативной памяти: «эксперты» читаются с диска по мере надобности. | 221 |
| 2026-10-16 | [PS5LM](https://github.com/cobanov/PS5LM) | llama.cpp прямо на взломанной PlayStation 5. | [375](https://news.ycombinator.com/item?id=50122431) |
| 2026-10-17 | [Llmspeed](https://llmspeed.dev/) | Показывает, с какой скоростью модель будет отвечать на выбранном железе. Полезно до покупки. | [331](https://news.ycombinator.com/item?id=50127979) |
| 2026-11-08 | [Llama-modchip](https://github.com/synchopate/llama-modchip) | DeepSeek на 284 млрд параметров на компьютере с 64 ГБ памяти и без видеокарты. | [487](https://news.ycombinator.com/item?id=50411961) |
| 2026-11-25 | [Bare Metal Qwen](https://github.com/alesha-pro/llm.asm/tree/main/02-baremetal-os) | Qwen запускается без операционной системы, код на ассемблере. | [240](https://news.ycombinator.com/item?id=50648365) |
| 2026-12-15 | [AMDA](https://github.com/cleett/amda) | Программы для видеокарт NVIDIA на картах AMD без пакета ROCm. Одна программа на Rust, 10 МБ. | [204](https://news.ycombinator.com/item?id=50906026) |
| 2026-12-21 | [Как начать с открытыми моделями](https://gist.github.com/abalashov/8d0dcc9f036381b235c0e229541b78c0) | Памятка для тех, кто слышал об открытых моделях, но ещё не пробовал. Выросла из комментария на форуме. | [1394](https://news.ycombinator.com/item?id=50991550) |
| 2026-12-22 | [Mesmer TTS](https://mesmer.tools/free-tools/tts-generator) | Синтез речи Kokoro, сжатый до 0,7 МБ. По словам автора, работает в 600–1200 раз быстрее реального времени прямо на странице. [Рассказ автора](../../_documents/originals/mesmer-tts/mesmer-tts.ru.md) переведён. | [244](https://news.ycombinator.com/item?id=51000025) |

## Обучение и устройство моделей

| Дата | Проект | Что это | Баллы |
| --- | --- | --- | ---: |
| 2026-09-18 | [Cactus Needle 3](https://cactuscompute.com/needle) | Модели на 8–29 МБ для вызова функций на устройстве. Делает компания, а не одиночка. | 236 |
| 2026-09-20 | [TinyBrains](https://tinybrains.dev) | Соревнование маленьких нейросетей в стратегических играх. | 116 |
| 2026-09-21 | [Kev](https://github.com/jaredpalmer/kev/tree/main) | Семейство маленьких моделей решений на основе Qwen3.5, похожих на Jev. | [463](https://news.ycombinator.com/item?id=49783999) |
| 2026-09-22 | [JevBench](https://benchmarkheaven.com/jev-models) | Сравнение моделей решений по точности, задержке и цене. | [154](https://news.ycombinator.com/item?id=49800574) |
| 2026-10-29 | [Doomformer](https://github.com/mottopanikeiku/doomformer) | Игра DOOM, записанная как трансформер. Родственник [NESformer](../../articles/2026/nesformer.md). | 132 |
| 2026-10-31 | [BootGPT](https://github.com/kerlenton/bootgpt) | Языковая модель, которая помещается в загрузочный сектор диска. | 109 |
| 2026-11-14 | [DeepSeek V3 на JAX](https://github.com/Vaibhaav-Tiwari/deepseek-v3-jax) | Три главные идеи DeepSeek V3 примерно в 190 строках. Учебная версия на 36,2 млн параметров обучена на MacBook Air на 207 старых детективах. | [276](https://news.ycombinator.com/item?id=50497589) |
| 2026-12-14 | [Grad](https://github.com/gradiated/grad) | Открытый набор для дообучения маленьких моделей на обезличенных записях из рабочих систем. | [234](https://news.ycombinator.com/item?id=50893397) |

## Агенты и помощники

| Дата | Проект | Что это | Баллы |
| --- | --- | --- | ---: |
| 2026-10-09 | [Big Arrow](https://github.com/franzenzenhofer/big-arrow-on-the-screen) | Агент рисует стрелки и подписи поверх экрана, чтобы показать, куда смотреть. | [421](https://news.ycombinator.com/item?id=50018817) |
| 2026-10-10 | [Talorys](https://github.com/rociiu/talorys) | Личный агент в собственном бесплатном аккаунте Cloudflare, с памятью и задачами. | [331](https://news.ycombinator.com/item?id=50031614) |
| 2026-10-15 | [SlopCodeBench, октябрь](https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/benchmarking-new-models-on-slop-code-bench.md) | Тест, где требования к программе открываются постепенно, как в настоящей работе. Лучший общий результат у Opus 5.5 и Astra. | [309](https://news.ycombinator.com/item?id=50108717) |
| 2026-10-18 | [Sphinx](https://sphinx-six-theta.vercel.app/) | Перед отправкой кода устраивает опрос: понимаете ли вы, что написал агент. | [253](https://news.ycombinator.com/item?id=50137950) |
| 2026-10-18 | [WhatsApp MCP](https://github.com/finereli/whatsapp-mcp) | Даёт Claude доступ к личным сообщениям WhatsApp. Проверьте, готовы ли вы открыть переписку модели. | [157](https://news.ycombinator.com/item?id=50145715) |
| 2026-10-25 | [GVS5H](https://github.com/slee-persis/GVS5H) | Похожая идея: пять Qwen3.8-27B в одной обвязке, заявлен уровень Fable 5. | 196 |
| 2026-10-31 | [Memdoor](https://github.com/guregodevo/memdoor/tree/main/examples/workflows/team-solve) | Команда из пяти моделей Qwen3.8-27B. По замеру автора обходит Fable 5 на трудных задачах LiveCodeBench. | [465](https://news.ycombinator.com/item?id=50320995) |
| 2026-11-22 | [Worker755](https://github.com/gulivan/worker755) | Игра наоборот: вы работаете помощником у языковой модели. | [363](https://news.ycombinator.com/item?id=50599762) |
| 2026-12-16 | [Opensky](https://github.com/saadkamal/opensky) | Открытая замена [Skydive](../../articles/2026/skydive.md) от OpenAI: агент управляет компьютером. | [615](https://news.ycombinator.com/item?id=50920909) |
| 2026-12-18 | [Divemakeup](https://github.com/web-casa/divemakeup) | Ещё одна замена Skydive, на Go, около 30 МБ. | [302](https://news.ycombinator.com/item?id=50947359) |

## Приложения для себя

| Дата | Проект | Что это | Баллы |
| --- | --- | --- | ---: |
| 2026-09-30 | [OpenDLSS](https://github.com/maanHimself/OpenDLSS-NR) | Нейросеть Nvidia DLSS 5 для улучшения графики, переписанная на Vulkan. | [279](https://news.ycombinator.com/item?id=49906100) |
| 2026-10-02 | [LDraw Nova](https://github.com/anteloc/ldraw-nova) | Модели из деталей LEGO по описанию: ИИ пишет код на языке LDraw. | [170](https://news.ycombinator.com/item?id=49937916) |
| 2026-10-04 | [SCM](https://github.com/allenv0/SCM) | Поиск по фотографиям и отдельным кадрам видео на Mac. | [184](https://news.ycombinator.com/item?id=49952111) |
| 2026-10-11 | [BetterWispr](https://betterwispr.com/) | Бесплатная диктовка для Mac, речь распознаётся на устройстве. | [220](https://news.ycombinator.com/item?id=50042333) |
| 2026-10-22 | [OnKey](https://github.com/dsmurrell/onkey) | Показывает, где вы поёте мимо нот. Автор сделал его, потому что поёт плохо. | [237](https://news.ycombinator.com/item?id=50195488) |
| 2026-10-26 | [Hob](https://github.com/FrigadeHQ/hob) | Помощник по файлам на локальных моделях, для Mac, Windows и Linux. | [180](https://news.ycombinator.com/item?id=50246238) |
| 2026-11-11 | [Yogurt](https://github.com/FrigadeHQ/yogurt) | Расшифровка и пересказ встреч на своём компьютере. Открытый код, лицензия MIT. | [308](https://news.ycombinator.com/item?id=50454625) |

## Творчество и оформление

| Дата | Проект | Что это | Баллы |
| --- | --- | --- | ---: |
| 2026-10-02 | [Холст для Opus 5.5](https://stillwet.art/) | Модель пишет картины на имитации холста с красками. | [392](https://news.ycombinator.com/item?id=49928566) |
| 2026-12-06 | [Приметы интерфейсов от ИИ](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) | Список признаков, по которым узнают страницы, сделанные моделью, и способы их избежать. | [1168](https://news.ycombinator.com/item?id=50783703) |
| 2026-12-12 | [No Slop UI](https://no-slop-ui.dev/) | Навык для агента, который убирает такие приметы. | [224](https://news.ycombinator.com/item?id=50865101) |

## Наука и безопасность

| Дата | Проект | Что это | Баллы |
| --- | --- | --- | ---: |
| 2026-10-07 | [11 квадратов](https://github.com/Queuingtheorydotcom/11SquaresFormalized) | Доказательство, как плотнее всего уложить 11 квадратов, записано с помощью ИИ для машинной проверки. | 119 |
| 2026-12-03 | [ArtexPot](https://github.com/NebuSec/ArtexPot) | Ловушка для атакующих агентов, которая сама взламывает взломщика. Перед использованием проверьте закон: ответная атака часто запрещена. | 158 |

## Как спорит сообщество

| Дата | Проект | Что это | Баллы |
| --- | --- | --- | ---: |
| 2026-10-12 | [Мораторий QGIS](https://github.com/qgis/QGIS-Enhancement-Proposals/pull/387) | Открытая картографическая система временно не принимает код, написанный ИИ. | [393](https://news.ycombinator.com/item?id=50054751) |
| 2026-12-19 | [Лицензия MITNC](https://github.com/the-shop/mitnc) | Вариант лицензии MIT с запретом на использование в Claude. Появилась после [ограничений Anthropic](../../articles/2026/pretraining-limits.md). | [2163](https://news.ycombinator.com/item?id=50966598) |
| 2026-12-20 | [Robotic](https://github.com/LEXUGE/robotic) | Правила, которые закрывают сайт от роботов Anthropic. Повод тот же. | [1661](https://news.ycombinator.com/item?id=50976255) |
| 2026-12-23 | [Настроения Hacker News](https://www.adriankrebs.ch/hn-lab-sentiment/) | График: как меняется отношение читателей к лабораториям и их моделям. | [493](https://news.ycombinator.com/item?id=51026332) |
## Как пополнять

Раз в неделю просматривайте ленты с темой 7 командой `python3 _agent/tools/feeds.py`. В таблицу попадает проект, у которого есть автор, открытая страница и понятная польза или красивая идея. Если автор подробно рассказал, что и как измерил, сохраните его текст и напишите разбор. Порядок описан в [правилах поиска](../../_agent/SEARCH.md).
