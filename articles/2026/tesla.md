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
---

# Сербские языковые модели для поиска в архиве

2026-11-26 · презентация проекта · [2026-W48](../../weeks/2026-W48.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md) · [Внедрения в компаниях](../../topics/04.md)

<!-- read -->
> **Читать полностью**
>
> - [Презентация языковых моделей проекта TESLA в пресс-центре УНС](../../_documents/originals/tesla/tesla.ru.md) · перевод с сербского · 3 мин · [оригинал](../../_documents/originals/tesla/tesla.original.md)
> - [Проект TESLA приносит новые языковые модели и инструменты для сербского языка](../../_documents/originals/tsl/tsl.ru.md) · перевод с сербского · 4 мин · [оригинал](../../_documents/originals/tsl/tsl.original.md)
> - [TeslaXLM: карточка многоязычного энкодера](../../_documents/originals/tx/tx.ru.md) · перевод с английского · 3 мин · [оригинал](../../_documents/originals/tx/tx.original.md)
> - [XLMali: карточка компактного энкодера](../../_documents/originals/xm/xm.ru.md) · перевод с сербского · 3 мин · [оригинал](../../_documents/originals/xm/xm.original.md)
> - [Tesla 81: карточка модели заполнения пропусков (fill-mask)](../../_documents/originals/t81/t81.ru.md) · перевод с сербского · 2 мин · [оригинал](../../_documents/originals/t81/t81.original.md)
> - [tesla.rgf.bg.ac.rs](../../_documents/originals/doc-710dbed34865/doc-710dbed34865.original.md) · оригинал, перевода пока нет
> - [portal.tesla.rgf.bg.ac.rs](../../_documents/originals/doc-3e4fbe0ee32e/doc-3e4fbe0ee32e.original.md) · оригинал, перевода пока нет
> - [Сербские языковые ресурсы и векторные модели](../../_documents/originals/srhf/srhf.original.md) · снимок ленты или каталога
<!-- /read -->

Команда Белградского университета представила результаты проекта TESLA. [TeslaXLM](../../_llms/te-sla--teslaxlm/index.md) и [XLMali](../../_llms/te-sla--xlmali/index.md) строят контекстные представления текста. [Tesla81](../../_llms/te-sla--tesla81/index.md) доступна для восстановления пропущенных слов. Отдельно представлен генеративный помощник [Orao2](../../_llms/tesla--orao2/index.md) со словарём для сербского языка. В сообщении команды открытая публикация последней модели ещё описана как план.

Для архива писем соберите пары запросов на латинице и кириллице, варианты фамилий по падежам и неоднозначные сокращения. Сначала проверьте полноту поиска исходного письма среди первых десяти результатов. Затем отдельно измерьте точность ответа и ссылки на нужное письмо. Так можно локализовать ошибку между поиском и генерацией.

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

- [tesla.rgf.bg.ac.rs](../../_documents/originals/doc-710dbed34865/doc-710dbed34865.original.md) · Снимок страницы · [tesla.rgf.bg.ac.rs](../../_sources/tesla.rgf.bg.ac.rs.md)
- [portal.tesla.rgf.bg.ac.rs](../../_documents/originals/doc-3e4fbe0ee32e/doc-3e4fbe0ee32e.original.md) · Снимок страницы · [portal.tesla.rgf.bg.ac.rs](../../_sources/portal.tesla.rgf.bg.ac.rs.md)
- [Презентация языковых моделей проекта TESLA в пресс-центре УНС](../../_documents/originals/tesla/tesla.original.md) · [Перевод](../../_documents/originals/tesla/tesla.ru.md) · Снимок страницы · [www.uns.org.rs](../../_sources/www.uns.org.rs.md)
- [Новые модели и инструменты TESLA для сербского языка](../../_documents/originals/tsl/tsl.original.md) · [Перевод](../../_documents/originals/tsl/tsl.ru.md) · Снимок страницы · [presscentar.uns.org.rs](../../_sources/presscentar.uns.org.rs.md)
- [Сербские языковые ресурсы и векторные модели](../../_documents/originals/srhf/srhf.original.md) · Снимок страницы · [huggingface.co](../../_sources/huggingface.co.md)
- [Карточка многоязычного энкодера TeslaXLM](../../_documents/originals/tx/tx.original.md) · [Перевод](../../_documents/originals/tx/tx.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
- [Карточка компактного энкодера XLMali](../../_documents/originals/xm/xm.original.md) · [Перевод](../../_documents/originals/xm/xm.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
- [Карточка модели заполнения пропусков](../../_documents/originals/t81/t81.original.md) · [Перевод](../../_documents/originals/t81/t81.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
<!-- /local-sources -->
