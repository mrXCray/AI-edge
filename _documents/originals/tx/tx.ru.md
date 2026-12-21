---
kind: translation
source_id: tx
source_card: _sources/tx.md
title: "TeslaXLM: карточка многоязычного энкодера"
original_title: "TeslaXLM"
date: null
added: '2026-12-21'
languages: [sr-Cyrl, ru]
translation_scope: full
original_path: _documents/originals/tx/tx.original.md
original_sha256: d414149c9b22699b0e5ebcaa6f13e7c44682b0c3860664dbdbc9d868471059e8
sources:
  - https://huggingface.co/te-sla/TeslaXLM
tags: [source, models, research]
translator: claude
---

# TeslaXLM: карточка многоязычного энкодера

[Оригинал](tx.original.md) · [Источник](../../../_sources/tx.md)

> Примечание переводчика: перевод карточки модели на Hugging Face. Оригинал двуязычный: сербский текст на кириллице продублирован английским с тем же содержанием; здесь он переведён один раз. Декоративная HTML-вёрстка и CSS-стили (аватары, флаг, плашки) опущены. Базовая модель — FacebookAI/xlm-roberta-large. Три графика результатов оценки в оригинале заданы лишь ссылками на файлы xlm-fm.png, xlm-pr.png, xlm-ds.png и в сохранённый текст не вошли. Код не переводился.

Метаданные карточки (в оригинале — YAML-заголовок):

```yaml
license: cc-by-sa-4.0
datasets:
- procesaur/ZNANJE
- procesaur/STARS
- procesaur/Vikipedija
- jerteh/SrpELTeC
- procesaur/kisobran
language:
- sr
- hr
base_model:
- FacebookAI/xlm-roberta-large
```

## TeslaXLM

Многоязычная модель, 561 миллион параметров.

Обучалась на корпусах сербского и сербскохорватского языков — 20 миллиардов слов.

Равная поддержка ввода на кириллице и латинице!

```python
>>> from transformers import pipeline
>>> unmasker = pipeline('fill-mask', model='te-sla/teslaXLM')
>>> unmasker("Kada bi čovek znao gde će pasti on bi<mask>.")
```

```python
>>> from transformers import AutoTokenizer, AutoModelForMaskedLM
>>> from torch import LongTensor, no_grad
>>> from scipy import spatial
>>> tokenizer = AutoTokenizer.from_pretrained('te-sla/teslaXLM')
>>> model = AutoModelForMaskedLM.from_pretrained('te-sla/teslaXLM', output_hidden_states=True)
>>> x = " pas"
>>> y = " mačka"
>>> z = " svemir"
>>> tensor_x = LongTensor(tokenizer.encode(x, add_special_tokens=False)).unsqueeze(0)
>>> tensor_y = LongTensor(tokenizer.encode(y, add_special_tokens=False)).unsqueeze(0)
>>> tensor_z = LongTensor(tokenizer.encode(z, add_special_tokens=False)).unsqueeze(0)
>>> model.eval()
>>> with no_grad():
>>>     vektor_x = model(input_ids=tensor_x).hidden_states[-1].squeeze()
>>>     vektor_y = model(input_ids=tensor_y).hidden_states[-1].squeeze()
>>>     vektor_z = model(input_ids=tensor_z).hidden_states[-1].squeeze()
>>>     print(spatial.distance.cosine(vektor_x, vektor_y))
>>>     print(spatial.distance.cosine(vektor_x, vektor_z))
```

## Оценка XLMR-моделей для сербского языка

(Заголовок оригинала: «Евалуација XLMR модела за српски језик» / «Serbian XLMR models evaluation results».) Под заголовком в оригинале размещены три изображения с результатами (xlm-fm.png, xlm-pr.png, xlm-ds.png); в сохранённом тексте их содержимого нет.

## Авторы и участники

- Автор: Михайло Шкорич (Mihailo Škorić), https://huggingface.co/procesaur (@procesaur).
- Редактор: Саша Петалинкар (Saša Petalinkar), https://huggingface.co/tanor (@tanor).
- Вычислительные ресурсы: проект TESLA, https://tesla.rgf.bg.ac.rs (@te-sla).
- Финансирование: Фонд науки (Fond za Nauku), https://fondzanauku.gov.rs/ (@fondzanauku_rs).

## Цитирование

Подпись к блоку в оригинале — «Cit.».

```bibtex
@incollection{skoric2025:juznoslovenskijezici,
  author       = {Škorić, Mihailo and Petalinkar, Saša},
  orcid        = {0000-0003-4811-8692 and 0009-0007-9664-3594},
  title        = {Quality Textual Corpora and New South Slavic Language Models},
  license      = {https://creativecommons.org/licenses/by/4.0/},
  booktitle    = {Proceedings of the International Conference South Slavic Languages in the Digital Environment JuDig : Thematic Collection of Papers},
  editor       = {Moskovljević Popović, Jasmina and Stanković, Ranka},
  isbn         = {978-86-6153-791-2},
  series       = {South Slavic Languages in the Digital Environment JuDig},
  publisher    = {University of Belgrade — Faculty of Philology},
  address      = {Belgrade},
  year         = {2025},
  volume       = {1},
  pages        = {337--348},
  note         = {19},
  doi          = {10.18485/judig.2025.1.ch19},
  doiurl       = {http://doi.fil.bg.ac.rs/volume.php?pt=eb_ser&issue=judig-2025-1&i=19},
  url          = {http://doi.fil.bg.ac.rs/pdf/eb_ser/judig/2025-1/judig-2025-1-ch19.pdf}
}
```

## Поддержка

Исследование проведено при поддержке Фонда науки Республики Сербия, № 7276, Text Embeddings – Serbian Language Applications – TESLA (в оригинале то же самое повторено по-английски: «This research was supported by the Science Fund of the Republic of Serbia, #7276, Text Embeddings - Serbian Language Applications - TESLA»).
