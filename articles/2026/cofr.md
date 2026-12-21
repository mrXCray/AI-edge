---
kind: article
title: IBM открыла код нейросетей на основе цепных дробей
added: '2026-12-19'
date: '2026-12-04'
date_kind: публикация кода
sources:
- https://research.ibm.com/blog/ibm-is-open-sourcing-cofrnets
- https://research.ibm.com/publications/non-expanding-gated-continued-fraction-architecture-for-feedforward-layers-in-language-models
- https://jantascope.in/ai-news/ibm-ne-opana-sorsa-kiyaa-cofrnets-ai-aarkitekchara-3050-kama-pairaameetarsa-men-behatara-pradarshana-kaa-daavaa
- https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/README.md
- https://arxiv.org/abs/2611.32041
languages:
- en
- hi
tags:
- architecture
- training
- research
- evaluation
models:
- ibm--cofrnets
related:
- articles/2026/spec.md
- articles/2026/qwen.md
text_type: original_analysis_ru
revised: '2026-12-21'
---

# IBM открыла код нейросетей на основе цепных дробей

2026-12-04 · публикация кода · [2026-W49](../../weeks/2026-W49.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md)

<!-- read -->
> **Читать полностью**
>
> - [IBM открывает код нейронных сетей на основе цепных дробей](../../_documents/originals/ibm/ibm.ru.md) · перевод с английского · 6 мин · [оригинал](../../_documents/originals/ibm/ibm.original.md)
> - [Слои прямого распространения языковой модели на основе цепных дробей с затвором без расширения размерности](../../_documents/originals/ibmp/ibmp.ru.md) · перевод с английского · 2 мин · [оригинал](../../_documents/originals/ibmp/ibmp.original.md) · сохранён фрагмент: Только аннотация доклада
> - [IBM открыла исходный код архитектуры ИИ CoFrNets: заявлена лучшая производительность при на 30–50% меньшем числе параметров](../../_documents/originals/cofrhi/cofrhi.ru.md) · перевод с хинди · 5 мин · [оригинал](../../_documents/originals/cofrhi/cofrhi.original.md) · сохранён фрагмент: Копия без заголовка, автора и даты, начинается с лида
> - [CoFrNets · русская версия README](../../_llms/ibm--cofrnets/readme.ru.md) · перевод с английского · 6 мин · [оригинал](../../_llms/ibm--cofrnets/readme.md)
> - [Spec-CoFrGeNet: репараметризация сетей на цепных дробях для стабильного и точного обучения](../../_documents/originals/specpaper/specpaper.ru.md) · перевод с английского · 55 мин · [оригинал, PDF](../../_documents/originals/specpaper/specpaper.original.pdf) · [Markdown](../../_documents/originals/specpaper/specpaper.text.md)
<!-- /read -->

IBM Research 4 декабря опубликовала в блоге и в репозитории на GitHub открытый код [CoFrNets](../../_llms/ibm--cofrnets/index.md), слоёв нейросети на цепных дробях, вместе с работами к конференции NeurIPS 2026. Для инженера это готовая заготовка для проверки замены полносвязных блоков языковой модели; заявленное сокращение числа параметров на 30–50% пока подтверждено только самой IBM.

## Что произошло

Цепная дробь — это «лестница» вложенных делений. В CoFrNet знаменатели на каждой ступени вычисляет обучаемая функция входа. Главное неудобство — деление: малый знаменатель даёт огромные активации и срывает обучение. Это следует из [блога IBM](../../_documents/originals/ibm/ibm.ru.md), раздел «Обучение: скорость, стабильность и экономность».

Блог называет три шага. Первый: запись дроби через многочлены-континуанты, при которой на одну лестницу нужно одно деление, остальное — сложения и умножения матриц. Второй: переписывание деления через логарифм и экспоненту, что убирает поэтапное обучение «слой за слоем». Третий: спектральная репараметризация, которая убирает подбор порога ε. Её разбирает отдельная заметка [про Spec-CoFrGeNet](spec.md).

В [README](../../_llms/ibm--cofrnets/readme.ru.md) описаны пакет `cofrnet` для PyTorch и четыре группы примеров: функции одной переменной, табличная классификация, языковые модели на базе nanoGPT и собственные модели. Код под лицензией Apache 2.0; каталог nanoGPT сохраняет лицензию MIT. Весов в карточке модели нет.

## Цифры и условия

Главная цифра: «на 30–50% меньше параметров при сопоставимом или лучшем качестве». В блоге она относится к затворной нерасширяющей архитектуре, заменяющей многослойные перцептроны в языковых моделях ([перевод блога](../../_documents/originals/ibm/ibm.ru.md), раздел «Обучение»). Таблиц, наборов данных и базовых линий в блоге нет. Хинди-заметка выносит цифру в заголовок, но оговаривает «в некоторых тестах» ([перевод](../../_documents/originals/cofrhi/cofrhi.ru.md), первый абзац и раздел о 30–50%).

Аннотация доклада NeurIPS называет модели, на которых проверяли: GPT-2, Llama-3, Mamba-2 и nano Llama-MoE ([перевод аннотации](../../_documents/originals/ibmp/ibmp.ru.md)). Числа 30–50% в аннотации нет. Там сказано лишь, что архитектура работает «аналогично или значительно лучше» прежней версии на цепных дробях.

Условия примеров в README: функции одной переменной — меньше минуты на CPU; табличный пример на наборе `magic` из UCI — около минуты на CPU; nanoGPT на 124 млн параметров и OpenWebText требует GPU ([README, раздел «Примеры»](../../_llms/ibm--cofrnets/readme.ru.md)). Это время запуска примеров, а не результат сравнения моделей.

О росте выигрыша с масштабом и об «ещё большем приросте» с Mixture-of-Experts блог пишет без чисел (раздел «Почему это важно»). Цифры препринта (перплексия, FLOPs) собраны в заметке [про Spec-CoFrGeNet](spec.md).

## Границы доказанного

Независимых повторений нет. Блог, README и хинди-заметка восходят к одному источнику — IBM. Заметка Jantascope пересказывает блог; её копия сохранена без заголовка, автора и даты, начинается с лида ([перевод, примечание переводчика](../../_documents/originals/cofrhi/cofrhi.ru.md)).

Копия страницы доклада на сайте IBM содержит только аннотацию ([перевод](../../_documents/originals/ibmp/ibmp.ru.md)): ни таблиц, ни методики, ни полного текста. Проверить цифру 30–50% по ней нельзя. Есть и расхождение: в копии страницы авторами указаны William Zhang, Pavithra Harsha и другие, а блог и README приписывают работу Amit Dhurandhar и соавторам. Причина неизвестна.

Перевод блога потерял иллюстрации и формулы ([примечание переводчика](../../_documents/originals/ibm/ibm.ru.md)). Утверждения о выгоде для GPU и о результатах на MoE в блоге не сопровождаются замерами. Меньше параметров не означает меньше времени шага: на это прямо указывает и хинди-заметка.

## Что проверить

**Разработка.** Возьмите пример nanoGPT на 124 млн параметров и обучите три варианта на одном корпусе и одном числе токенов: стандартный MLP, нерасширенный MLP с тем же числом параметров, что у CoFrNet, и замену на CoFrNet. Запишите число параметров, время шага, пиковую память, долю шагов с NaN или скачками потерь и итоговую потерю на отложенной выборке. Заявление не подтверждено, если при равном времени обучения CoFrNet проигрывает нерасширенному MLP.

**ИТ-директор.** Повторите сравнение при двух-трёх инициализациях и отдельно измерьте вывод на целевом GPU. Сокращение параметров на треть окупается, только если падает задержка или стоимость токена.

**CISO.** Зафиксируйте коммит репозитория (в README он указан хешем `ccc2c48…`), установите пакет в изолированное окружение и сверьте зависимости. Установка `uv pip install -e ./core` исполняет код третьей стороны.

## Связанные материалы

- [Спектральное ограничение для устойчивого обучения сетей на цепных дробях](spec.md)
- [Qwen4-35B-A3B и память за пределами активных экспертов](qwen.md)

## Источники

- [IBM Research](../../_sources/ibm.md) · [IBM открывает код нейронных сетей на основе цепных дробей](https://research.ibm.com/blog/ibm-is-open-sourcing-cofrnets)
- [IBM Research · NeurIPS](../../_sources/ibmp.md) · [Слои языковой модели на основе цепных дробей с управляемым затвором без расширения размерности](https://research.ibm.com/publications/non-expanding-gated-continued-fraction-architecture-for-feedforward-layers-in-language-models)
- [जनतास्कोप · Jantascope](../../_sources/cofrhi.md) · [IBM открыла архитектуру CoFrNets](https://jantascope.in/ai-news/ibm-ne-opana-sorsa-kiyaa-cofrnets-ai-aarkitekchara-3050-kama-pairaameetarsa-men-behatara-pradarshana-kaa-daavaa)
- [IBM · GitHub](../../_sources/cofrrepo.md) · [Код, примеры и публикации о сетях на основе цепных дробей](https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/README.md)
- [IBM · arXiv](../../_sources/specpaper.md) · [Стабилизация обучения сетей на основе цепных дробей](https://arxiv.org/abs/2611.32041)

[Перевод README с формулой и примерами](../../_llms/ibm--cofrnets/readme.ru.md)

<!-- local-sources -->
## Локальные копии источников

- [IBM открывает код нейронных сетей на основе цепных дробей](../../_documents/originals/ibm/ibm.original.md) · [Перевод](../../_documents/originals/ibm/ibm.ru.md) · Снимок страницы · [research.ibm.com](../../_sources/research.ibm.com.md)
- [Слои языковой модели на основе цепных дробей с управляемым затвором без расширения размерности](../../_documents/originals/ibmp/ibmp.original.md) · [Перевод](../../_documents/originals/ibmp/ibmp.ru.md) · Фрагмент · [research.ibm.com](../../_sources/research.ibm.com.md)
- [IBM открыла архитектуру CoFrNets](../../_documents/originals/cofrhi/cofrhi.original.md) · [Перевод](../../_documents/originals/cofrhi/cofrhi.ru.md) · Фрагмент · [jantascope.in](../../_sources/jantascope.in.md)
- [Код, примеры и публикации о сетях на основе цепных дробей](../../_llms/ibm--cofrnets/readme.md) · MD · [github.com](../../_sources/github.com.md)
- [Стабилизация обучения сетей на основе цепных дробей](../../_documents/originals/specpaper/specpaper.original.pdf) · [Перевод](../../_documents/originals/specpaper/specpaper.ru.md) · [Markdown](../../_documents/originals/specpaper/specpaper.text.md) · PDF · [arxiv.org](../../_sources/arxiv.org.md)
<!-- /local-sources -->
