---
kind: article
title: Сербские языковые модели для поиска в архиве
added: '2026-12-19'
date: '2026-11-26'
date_kind: презентация проекта
sources:
- https://tesla.rgf.bg.ac.rs/
- https://portal.tesla.rgf.bg.ac.rs/
- https://www.uns.org.rs/desk/UNS-news/194604/jezicki-modeli-tesla-predstavljeni-u-pres-centru-uns-a-ai-alati-koji-prepoznaju-specificnosti-srpskog-jezika-i-olaksavaju-novinarska-istrazivanja.html
- https://presscentar.uns.org.rs/info/7525/projekat-tesla-donosi-nove-jezicke-modele-i-alate-za-srpski.html
- https://huggingface.co/te-sla
- https://huggingface.co/te-sla/TeslaXLM
- https://huggingface.co/te-sla/XLMali
- https://huggingface.co/te-sla/Tesla81
languages:
- sr-Cyrl
- sr-Latn
- en
tags:
- research
- models
- retrieval
- adoption
models:
- te-sla--teslaxlm
- te-sla--xlmali
- te-sla--tesla81
- tesla--orao2
related:
- articles/2026/jina.md
- articles/2026/embed.md
text_type: original_analysis_ru
revised: '2026-12-23'
---

# Сербские языковые модели для поиска в архиве

2026-11-26 · презентация проекта · [2026-W48](../../weeks/2026-W48.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md) · [Внедрения в компаниях](../../topics/04.md)

<!-- read -->
> **Источники и переводы**
>
> - [Лента новостей проекта TESLA, ноябрь и начало декабря 2026 года](../../_documents/originals/doc-710dbed34865/doc-710dbed34865.ru.md) · перевод с сербского · 3 мин · [оригинал](../../_documents/originals/doc-710dbed34865/doc-710dbed34865.original.md)
> - [TESLA: инструменты для сербского языка](../../_documents/originals/doc-3e4fbe0ee32e/doc-3e4fbe0ee32e.c40be237ae69.ru.md) · перевод с сербского · 3 мин · [оригинал](../../_documents/originals/doc-3e4fbe0ee32e/doc-3e4fbe0ee32e.c40be237ae69.original.md)
> - [Презентация языковых моделей проекта TESLA в пресс-центре УНС](../../_documents/originals/tesla/tesla.ru.md) · перевод с сербского · 3 мин · [оригинал](../../_documents/originals/tesla/tesla.original.md)
> - [Проект TESLA приносит новые языковые модели и инструменты для сербского языка](../../_documents/originals/tsl/tsl.1a674c93fb5f.ru.md) · перевод с сербского · 10 мин · [оригинал](../../_documents/originals/tsl/tsl.1a674c93fb5f.original.md)
> - [TeslaXLM: карточка многоязычного энкодера](../../_documents/originals/tx/tx.ru.md) · перевод с английского · 4 мин · [оригинал](../../_documents/originals/tx/tx.original.md)
> - [XLMali: карточка компактного энкодера](../../_documents/originals/xm/xm.ru.md) · перевод с сербского · 4 мин · [оригинал](../../_documents/originals/xm/xm.original.md)
> - [Tesla 81: карточка модели заполнения пропусков (fill-mask)](../../_documents/originals/t81/t81.ru.md) · перевод с сербского · 2 мин · [оригинал](../../_documents/originals/t81/t81.original.md)
> - [Сербские языковые ресурсы и векторные модели](../../_documents/originals/srhf/srhf.original.md) · снимок ленты или каталога
<!-- /read -->

Команда Белградского университета 26 ноября 2026 года публично показала итоги трёхлетнего проекта TESLA: открытые модели и корпуса для сербского языка. Для ИТ-директора или разработчика с архивом на сербском это готовая основа для поиска и разметки текста. Главная генеративная модель проекта, Orao2, по сообщению команды, ещё не опубликована.

## Что произошло

Проект TESLA (Text Embeddings Serbian Language Applications) длился три года: в сообщении команды указаны 2023–2026, в подробном описании 2024–2026 ([перевод](../../_documents/originals/tsl/tsl.1a674c93fb5f.ru.md)). Его вели Горно-геологический и Филологический факультеты Белградского университета при поддержке общества JeRTeh. Финансировал Фонд науки Республики Сербия, программа PRIZMA, номер 7276. Результаты показали в пресс-центре Союза журналистов Сербии: сообщения УНС ([перевод](../../_documents/originals/tesla/tesla.ru.md)) и пресс-центра ([перевод](../../_documents/originals/tsl/tsl.1a674c93fb5f.ru.md)) датированы 26 ноября. Первое пишет, что проект представили «вчера», поэтому точный день презентации по текстам не определён.

В набор входят энкодеры [TeslaXLM](../../_llms/te-sla--teslaxlm/index.md) и [XLMali](../../_llms/te-sla--xlmali/index.md), модель заполнения пропусков [Tesla81](../../_llms/te-sla--tesla81/index.md), инструменты распознавания имён и эмоций и генеративная модель [Orao2](../../_llms/tesla--orao2/index.md). Проф. Ранка Станкович описывает пример для журналистов: система выделяет в тексте имена и организации, связывает их с записями Викиданных и тем отличает Теслу-учёного от одноимённой компании. Энкодер — модель, которая превращает текст в векторы для поиска и разметки.

## Цифры и условия

- TeslaXLM: 561 млн параметров, база xlm-roberta-large. XLMali: 279 млн параметров, база xlm-roberta-base. Обе обучены на корпусах сербского и сербскохорватского языков объёмом 20 млрд слов, поддерживают кириллицу и латиницу, лицензия CC BY-SA 4.0 по метке карточки ([перевод карточки TeslaXLM](../../_documents/originals/tx/tx.ru.md), [перевод карточки XLMali](../../_documents/originals/xm/xm.ru.md)).
- Tesla81: база jerteh/Jerteh-81, те же корпуса, лицензия CC BY-SA 4.0 по метке карточки; число параметров в карточке не указано ([перевод карточки](../../_documents/originals/t81/t81.ru.md)).
- Корпус Kišobran: более 18 млрд слов. Корпус академического языка Znanje: более 2 млрд слов. Википедия и Викитека: более 330 млн слов. Сравнения из современного сербского: более 10 000 ([перевод сообщения пресс-центра](../../_documents/originals/tsl/tsl.1a674c93fb5f.ru.md)).
- Размеченные наборы: более 150 000 предложений с именованными сущностями и ссылками на Викиданные, 23 000 предложений с 19 типами отношений, около 34 600 сообщений из Reddit и X с восемью эмоциями (Social-Emo.SR).
- Orao2 команда называет «крупнейшей языковой моделью, специально адаптированной к сербскому». Её словарь создан для сербского, обучение шло на Национальной платформе ИИ. В ней 9 млрд параметров ([перевод, раздел «Векторные модели»](../../_documents/originals/tsl/tsl.1a674c93fb5f.ru.md)). Публикацию в открытом доступе обещают «в ближайшие дни» и по разрешительной лицензии. Данные оценки не указаны.
- В обучающие тексты входили газеты за два десятилетия, главным образом «Политика». Таблоиды в корпус не вошли, соцсети представлены очень ограниченно ([перевод сообщения УНС](../../_documents/originals/tesla/tesla.ru.md)).

## Границы доказанного

Заявления о Orao2, Kišobran и Znanje пока известны только из сообщения команды. Весов Orao2 нет и на Hugging Face: на 21 декабря у организации te-sla 15 моделей, все созданы до 8 сентября ([сохранённый список](../../_documents/feeds/metadata/te-sla-models.json)). Размер 9 млрд назван только в полном тексте сообщения. 21 декабря мы убрали это число из карточки как неподтверждённое, потому что в прежней копии второй части текста не было. Теперь оно возвращено. На какой базе построена модель, не сказано. Слова «крупнейший» и «лучший для сербского» не сопровождаются сравнением.

Качество TeslaXLM и XLMali показано только графиками авторов, без таблиц и методики. Графики сохранены и вставлены в переводы карточек ([TeslaXLM](../../_documents/originals/tx/tx.ru.md), [XLMali](../../_documents/originals/xm/xm.ru.md)), числовых подписей на них нет, ниже значения прочитаны по шкале. TeslaXLM в среднем выше xlm-roberta-large в заполнении маски (около 0,55 против 0,52) и распознавании пар (около 0,87 против 0,79), в классификации почти вровень (около 0,74). XLMali обходит свою основу xlm-roberta-base в заполнении маски и распознавании пар на 0,01–0,02, но в классификации в среднем ниже её (около 0,70 против 0,72), заметнее всего в распознавании эмоций (около 0,46 против 0,53). В примерах кода карточки XLMali указан идентификатор te-sla/teslaXLM, то есть пример загружает другую модель.

Утверждение, что система отличает Теслу-учёного от автомобильной компании, дано как пример использования. Метрик связывания с Викиданными и поиска по газетному архиву нет. Это прототипный сценарий, а не измерение.

## Что проверить

**Разработка.** Соберите контрольный набор из архива: пары запросов на латинице и кириллице, фамилии в разных падежах, омонимы вроде «око» и сокращения. Для каждого запроса отметьте нужное письмо. Сравните TeslaXLM, XLMali и ваш текущий поиск по доле запросов, где нужный документ попал в первые десять результатов. Если TeslaXLM не лучше базовой xlm-roberta-large на ваших данных, преимущество от дообучения не подтверждено.

**Разработка.** После этого отдельно измерьте точность ответа и ссылки на нужное письмо, когда Orao2 станет доступна. Так ошибку можно отнести либо к поиску, либо к генерации.

**Лицензия.** CC BY-SA 4.0 позволяет скачать TeslaXLM, XLMali и Tesla81, запускать и дообучать их для своих задач. Указание авторства и та же лицензия для производных работ требуются, только если модель или её дообученную версию публикуют. Проверьте, появились ли веса Orao2 на Hugging Face, и запишите дату и лицензию.

## Связанные материалы

- [Jina оценивает варианты решения до генерации ответа](jina.md)
- [EmbeddingGemma для поиска по медицинским текстам и изображениям](embed.md)

## Источники

- [Удружење новинара Србије](../../_sources/tesla.md) · [Презентация языковых моделей проекта TESLA в пресс-центре УНС](https://www.uns.org.rs/desk/UNS-news/194604/jezicki-modeli-tesla-predstavljeni-u-pres-centru-uns-a-ai-alati-koji-prepoznaju-specificnosti-srpskog-jezika-i-olaksavaju-novinarska-istrazivanja.html)
- [UNS Press centar](../../_sources/tsl.md) · [Новые модели и инструменты TESLA для сербского языка](https://presscentar.uns.org.rs/info/7525/projekat-tesla-donosi-nove-jezicke-modele-i-alate-za-srpski.html)
- [Университет Белграда · Hugging Face](../../_sources/srhf.md) · [Сербские языковые ресурсы и векторные модели](https://huggingface.co/te-sla)
- [te-sla · Hugging Face](../../_sources/tx.md) · [Карточка многоязычного энкодера TeslaXLM](https://huggingface.co/te-sla/TeslaXLM)
- [te-sla · Hugging Face](../../_sources/xm.md) · [Карточка компактного энкодера XLMali](https://huggingface.co/te-sla/XLMali)
- [te-sla · Hugging Face](../../_sources/t81.md) · [Карточка модели заполнения пропусков](https://huggingface.co/te-sla/Tesla81)

[Сайт проекта](https://tesla.rgf.bg.ac.rs/) · [Портал ресурсов](https://portal.tesla.rgf.bg.ac.rs/)

<!-- local-sources -->
## Локальные копии источников

- [tesla.rgf.bg.ac.rs](../../_documents/originals/doc-710dbed34865/doc-710dbed34865.original.md) · [Перевод](../../_documents/originals/doc-710dbed34865/doc-710dbed34865.ru.md) · Снимок страницы · [tesla.rgf.bg.ac.rs](../../_sources/tesla.rgf.bg.ac.rs.md)
- [portal.tesla.rgf.bg.ac.rs](../../_documents/originals/doc-3e4fbe0ee32e/doc-3e4fbe0ee32e.original.md) · Снимок страницы · [portal.tesla.rgf.bg.ac.rs](../../_sources/portal.tesla.rgf.bg.ac.rs.md)
- [Презентация языковых моделей проекта TESLA в пресс-центре УНС](../../_documents/originals/tesla/tesla.original.md) · [Перевод](../../_documents/originals/tesla/tesla.ru.md) · Снимок страницы · [www.uns.org.rs](../../_sources/www.uns.org.rs.md)
- [Новые модели и инструменты TESLA для сербского языка](../../_documents/originals/tsl/tsl.1a674c93fb5f.original.md) · [Перевод](../../_documents/originals/tsl/tsl.1a674c93fb5f.ru.md) · Полная редакция от 23 декабря · [прежняя копия](../../_documents/originals/tsl/tsl.original.md) · [её перевод](../../_documents/originals/tsl/tsl.ru.md) · [presscentar.uns.org.rs](../../_sources/presscentar.uns.org.rs.md)
- [Сербские языковые ресурсы и векторные модели](../../_documents/originals/srhf/srhf.original.md) · Снимок страницы · [huggingface.co](../../_sources/huggingface.co.md)
- [Карточка многоязычного энкодера TeslaXLM](../../_documents/originals/tx/tx.original.md) · [Перевод](../../_documents/originals/tx/tx.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
- [Карточка компактного энкодера XLMali](../../_documents/originals/xm/xm.original.md) · [Перевод](../../_documents/originals/xm/xm.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
- [Карточка модели заполнения пропусков](../../_documents/originals/t81/t81.original.md) · [Перевод](../../_documents/originals/t81/t81.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
<!-- /local-sources -->
