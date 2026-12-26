---
kind: source
title: 'FLUNG 8B: обучение языковой модели на потоках с нуля'
added: '2026-12-23'
author: 'Adnen Abdessaied и соавторы · Black Forest Labs'
language: en
original_title: 'Towards Training Your Language Flow Model from Scratch'
sources:
- https://arxiv.org/abs/2612.06003
tags:
- source
date: '2026-12-03'
---

# FLUNG 8B: обучение языковой модели на потоках с нуля

Adnen Abdessaied и соавторы · Black Forest Labs · en · 2026-12-03

[Оригинал · Towards Training Your Language Flow Model from Scratch](https://arxiv.org/abs/2612.06003)

Препринт: рецепт обучения, сравнение с диффузионными моделями, ускорение дистилляцией.

## О чём статья

> Эта аннотация написана для книги по [карточке модели](../_documents/originals/flung-card/flung-card.ru.md). Это не перевод авторского абстракта. Перевода статьи нет: 23 декабря 2026 года его остановил фильтр безопасности. Полный текст на английском, 21 страница: [PDF](../_documents/originals/flung-paper/flung-paper.original.pdf) · [Markdown](../_documents/originals/flung-paper/flung-paper.text.md).

Авторы из Black Forest Labs проверяют, можно ли писать текст тем же способом, каким их генератор FLUX рисует картинки. Обычная языковая модель выдаёт токены по одному. Эта набрасывает сразу блок из 128 токенов в виде шума и за несколько десятков шагов уточняет его целиком.

Так с нуля, на открытых данных, обучена модель FLUNG 8B. Авторы называют её конкурентоспособной с открытыми моделями дискретной диффузии в математике, коде и следовании инструкциям. За один проход она выдаёт до 6,5 токена.

Это исследовательский образец. Обучали его в основном на английских текстах и коде, на других языках не оценивали. Коммерческое применение запрещает лицензия.

За подробностями оценки, результатами моделей для сравнения и полным списком обучающих данных карточка отсылает к самой статье.

## Разборы

- [Авторы FLUX научили потоковую модель писать текст блоками по 128 токенов](../articles/2026/flung.md)

<!-- publisher -->
Издатель · [Black Forest Labs](../publishers/bfl.md)
<!-- /publisher -->

<!-- source-ledger -->
## Копии и доступ

[arxiv.org](arxiv.org.md) · [PDF · flung-paper](../_documents/originals/flung-paper/flung-paper.original.pdf) · [Markdown · flung-paper](../_documents/originals/flung-paper/flung-paper.text.md)
<!-- /source-ledger -->
