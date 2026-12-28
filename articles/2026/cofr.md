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
- https://arxiv.org/abs/2611.26835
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
revised: '2026-12-23'
---

# IBM открыла код нейросетей на основе цепных дробей

2026-12-04 · публикация кода · [2026-W49](../../weeks/2026-W49.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md)

<!-- read -->
> **Источники и переводы**
>
> - [IBM открывает код нейронных сетей на основе цепных дробей](../../_documents/originals/ibm/ibm.ru.md) · перевод с английского · 6 мин · [оригинал](../../_documents/originals/ibm/ibm.original.md)
> - [Слои прямого распространения языковой модели на основе цепных дробей с затвором без расширения размерности](../../_documents/originals/ibmp/ibmp.8ca49b4016da.ru.md) · перевод с английского · 2 мин · [оригинал](../../_documents/originals/ibmp/ibmp.8ca49b4016da.original.md)
> - [IBM открыла исходный код архитектуры ИИ CoFrNets: заявлена лучшая производительность при числе параметров на 30–50% меньше](../../_documents/originals/cofrhi/cofrhi.865b98b6d910.ru.md) · перевод с хинди · 6 мин · [оригинал](../../_documents/originals/cofrhi/cofrhi.865b98b6d910.original.md)
> - [CoFrNets · русская версия README](../../_llms/ibm--cofrnets/readme.ru.md) · перевод с английского · 6 мин · [оригинал](../../_llms/ibm--cofrnets/readme.md)
> - [Spec-CoFrGeNet: репараметризация сетей на цепных дробях для стабильного и точного обучения](../../_documents/originals/specpaper/specpaper.ru.md) · перевод с английского · 55 мин · [оригинал, PDF](../../_documents/originals/specpaper/specpaper.original.pdf) · [Markdown](../../_documents/originals/specpaper/specpaper.text.md)
> - [Архитектура на цепных дробях с затвором и без расширения для слоёв прямого распространения в языковых моделях](../../_documents/originals/ibmp-pdf/ibmp-pdf.ru.md) · перевод с английского · 44 мин · [оригинал, PDF](../../_documents/originals/ibmp-pdf/ibmp-pdf.original.pdf) · [Markdown](../../_documents/originals/ibmp-pdf/ibmp-pdf.text.md)
<!-- /read -->

IBM Research 4 декабря опубликовала в блоге и в репозитории на GitHub открытый код [CoFrNets](../../_llms/ibm--cofrnets/index.md), слоёв нейросети на цепных дробях, вместе с работами к конференции NeurIPS 2026. Для инженера это готовая заготовка для проверки замены полносвязных блоков языковой модели. Сокращение числа параметров на 30–50% показано в таблицах работы, но измерила его только сама IBM.

## Что произошло

Цепная дробь — это «лестница» вложенных делений. В CoFrNet знаменатели на каждой ступени вычисляет обучаемая функция входа. Главное неудобство — деление: малый знаменатель даёт огромные активации и срывает обучение. Это следует из [блога IBM](../../_documents/originals/ibm/ibm.ru.md), раздел «Обучение: скорость, стабильность и экономность».

Блог называет три шага. Первый: запись дроби через многочлены-континуанты, при которой на одну лестницу нужно одно деление, остальное — сложения и умножения матриц. Второй: переписывание деления через логарифм и экспоненту, что убирает поэтапное обучение «слой за слоем». Третий: спектральная репараметризация, которая убирает подбор порога ε. Её разбирает отдельная заметка [про Spec-CoFrGeNet](spec.md).

В [README](../../_llms/ibm--cofrnets/readme.ru.md) описаны пакет `cofrnet` для PyTorch и четыре группы примеров: функции одной переменной, табличная классификация, языковые модели на базе nanoGPT и собственные модели. Код под лицензией Apache 2.0; каталог nanoGPT сохраняет лицензию MIT. Весов в карточке модели нет.

## Цифры и условия

Главная цифра: «на 30–50% меньше параметров при сопоставимом или лучшем качестве». В блоге она относится к затворной нерасширяющей архитектуре, заменяющей многослойные перцептроны в языковых моделях ([перевод блога](../../_documents/originals/ibm/ibm.ru.md), раздел «Обучение»). Таблиц в блоге нет, они есть в самой работе ([перевод препринта, таблицы 2–7](../../_documents/originals/ibmp-pdf/ibmp-pdf.ru.md)). Главный вариант там назван CoFrGeNet-FNG.

| Исходная модель | Было | Стало | Что показано |
| --- | ---: | ---: | --- |
| GPT2-xl | 1,5 млрд | 985 млн | Перплексия на PTB 29,87 против 30,12 (обучение на OpenWebText) |
| Llama | 3,2 млрд | 2,1 млрд | Лучше исходной в 5 из 8 тестов, хуже в wino, hswag и boolq |
| Mamba-2 | 3,2 млрд | 2,1 млрд | Лучше в 4 из 8 тестов |
| Llama-MoE | 403 млн | 204 млн | Лучше в 6 из 8 тестов, но boolq 0,532 против 0,608 |

То есть плотные модели теряют примерно треть параметров, а MoE — половину. Важен контрольный вариант NG: обычный слой с затвором, ужатый до того же размера, без цепных дробей. В GPT2-xl он заметно хуже (35,98 на PTB). В Llama разрыв с ним мал: 0,294 против 0,277 в openqa.

Скорость обучения Llama выросла с 235 до 306 млрд токенов в день, операций на токен стало 12,5 вместо 19,3 GF. Но у NG числа те же, значит, выигрыш даёт размер, а не цепные дроби. Квантование до 4 бит снизило пик памяти с 8,35 до 2,36 ГБ почти без потери точности.

Хинди-статья выносит цифру в заголовок, но оговаривает «в некоторых тестах» ([перевод](../../_documents/originals/cofrhi/cofrhi.865b98b6d910.ru.md), раздел о 30–50%).

Аннотация доклада NeurIPS называет модели, на которых проверяли: GPT-2, Llama-3, Mamba-2 и nano Llama-MoE ([перевод аннотации](../../_documents/originals/ibmp/ibmp.8ca49b4016da.ru.md)). Числа 30–50% в аннотации нет. Там сказано лишь, что архитектура работает «аналогично или значительно лучше» прежней версии на цепных дробях.

Условия примеров в README: функции одной переменной — меньше минуты на CPU; табличный пример на наборе `magic` из UCI — около минуты на CPU; nanoGPT на 124 млн параметров и OpenWebText требует GPU ([README, раздел «Примеры»](../../_llms/ibm--cofrnets/readme.ru.md)). Это время запуска примеров, а не результат сравнения моделей.

О росте выигрыша с масштабом и об «ещё большем приросте» с Mixture-of-Experts блог пишет без чисел (раздел «Почему это важно»). В работе для MoE есть одна проверка: ошибка на проверочных данных 2,92 против 3,01 ([рисунок 2](../../_documents/originals/ibmp-pdf/ibmp-pdf.ru.md)). Цифры препринта (перплексия, FLOPs) собраны в заметке [про Spec-CoFrGeNet](spec.md).

## Границы доказанного

Независимых повторений нет. Блог, README, препринт и хинди-статья восходят к одному источнику — IBM. Статья Jantascope от 5 декабря пересказывает блог, её источниками названы IBM Research, доклад NeurIPS и The Next Web ([перевод](../../_documents/originals/cofrhi/cofrhi.865b98b6d910.ru.md)).

Копия страницы доклада на сайте IBM содержит только аннотацию и сведения о докладе ([перевод](../../_documents/originals/ibmp/ibmp.8ca49b4016da.ru.md)), методика и таблицы есть в препринте. Авторы везде одни: Amit Dhurandhar и соавторы. В прежней версии разбора говорилось о расхождении с William Zhang и Pavithra Harsha: эти имена попали в старую копию из блока «Related» и к работе не относятся.

Препринт оговаривает пределы. Крупные MoE не проверены из-за нехватки ресурсов, экономной по памяти реализации на ядрах Triton нет, сети по-прежнему уязвимы для инъекций промпта и галлюцинаций. При обучении GPT2-xl на GneissWeb исходная модель на PTB осталась лучше: 29,07 против 29,68 (таблица 3).

Перевод блога потерял иллюстрации и формулы ([примечание переводчика](../../_documents/originals/ibm/ibm.ru.md)). Меньше параметров не означает меньше времени шага: на это прямо указывает и хинди-заметка.

## Что проверить

**Разработка.** Возьмите пример nanoGPT на 124 млн параметров и обучите три варианта на одном корпусе и одном числе токенов: стандартный MLP, нерасширенный MLP с тем же числом параметров, что у CoFrNet (в препринте он обозначен NG), и замену на CoFrNet. Запишите число параметров, время шага, пиковую память, долю шагов с NaN или скачками потерь и итоговую потерю на отложенной выборке. Заявление не подтверждено, если при равном времени обучения CoFrNet проигрывает нерасширенному MLP.

**ИТ-директор.** Повторите сравнение при двух-трёх инициализациях и отдельно измерьте вывод на целевом GPU. Сокращение параметров на треть окупается, только если падает задержка или стоимость токена.

**CISO.** Зафиксируйте коммит репозитория (в README он указан хешем `ccc2c48…`), установите пакет в изолированное окружение и сверьте зависимости. Установка `uv pip install -e ./core` исполняет код третьей стороны.

## Связанные материалы

- [Спектральное ограничение для устойчивого обучения сетей на цепных дробях](spec.md)
- [Qwen4-35B-A3B и память за пределами активных экспертов](qwen.md)

## Источники

- [IBM Research](../../_sources/ibm.md) · [IBM открывает код нейронных сетей на основе цепных дробей](https://research.ibm.com/blog/ibm-is-open-sourcing-cofrnets)
- [IBM Research · NeurIPS](../../_sources/ibmp.md) · [Слои языковой модели на основе цепных дробей с управляемым затвором без расширения размерности](https://research.ibm.com/publications/non-expanding-gated-continued-fraction-architecture-for-feedforward-layers-in-language-models)
- [IBM Research · arXiv](../../_sources/ibmp-pdf.md) · [Полный текст работы о слоях на цепных дробях](https://arxiv.org/abs/2611.26835)
- [जनतास्कोप · Jantascope](../../_sources/cofrhi.md) · [IBM открыла архитектуру CoFrNets](https://jantascope.in/ai-news/ibm-ne-opana-sorsa-kiyaa-cofrnets-ai-aarkitekchara-3050-kama-pairaameetarsa-men-behatara-pradarshana-kaa-daavaa)
- [IBM · GitHub](../../_sources/cofrrepo.md) · [Код, примеры и публикации о сетях на основе цепных дробей](https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/README.md)
- [IBM · arXiv](../../_sources/specpaper.md) · [Стабилизация обучения сетей на основе цепных дробей](https://arxiv.org/abs/2611.32041)

[Перевод README с формулой и примерами](../../_llms/ibm--cofrnets/readme.ru.md)

<!-- local-sources -->
## Локальные копии источников

- [IBM открывает код нейронных сетей на основе цепных дробей](../../_documents/originals/ibm/ibm.original.md) · [Перевод](../../_documents/originals/ibm/ibm.ru.md) · Снимок страницы · [research.ibm.com](../../_sources/research.ibm.com.md)
- [Слои языковой модели на основе цепных дробей с управляемым затвором без расширения размерности](../../_documents/originals/ibmp/ibmp.8ca49b4016da.original.md) · [Перевод](../../_documents/originals/ibmp/ibmp.8ca49b4016da.ru.md) · Полная редакция от 23 декабря · [прежняя копия](../../_documents/originals/ibmp/ibmp.original.md) · [её перевод](../../_documents/originals/ibmp/ibmp.ru.md) · [research.ibm.com](../../_sources/research.ibm.com.md)
- [IBM открыла архитектуру CoFrNets](../../_documents/originals/cofrhi/cofrhi.865b98b6d910.original.md) · [Перевод](../../_documents/originals/cofrhi/cofrhi.865b98b6d910.ru.md) · Полная редакция от 23 декабря · [прежняя копия](../../_documents/originals/cofrhi/cofrhi.original.md) · [её перевод](../../_documents/originals/cofrhi/cofrhi.ru.md) · [jantascope.in](../../_sources/jantascope.in.md)
- [Код, примеры и публикации о сетях на основе цепных дробей](../../_llms/ibm--cofrnets/readme.md) · MD · [github.com](../../_sources/github.com.md)
- [Стабилизация обучения сетей на основе цепных дробей](../../_documents/originals/specpaper/specpaper.original.pdf) · [Перевод](../../_documents/originals/specpaper/specpaper.ru.md) · [Markdown](../../_documents/originals/specpaper/specpaper.text.md) · PDF · [arxiv.org](../../_sources/arxiv.org.md)
- [Полный текст работы IBM о слоях на цепных дробях](../../_documents/originals/ibmp-pdf/ibmp-pdf.original.pdf) · PDF · [Markdown](../../_documents/originals/ibmp-pdf/ibmp-pdf.text.md) · [Перевод](../../_documents/originals/ibmp-pdf/ibmp-pdf.ru.md) · [arxiv.org](../../_sources/arxiv.org.md)
<!-- /local-sources -->
