---
kind: translation
source_id: xm
source_card: _sources/xm.md
title: "XLMali: карточка компактного энкодера"
original_title: "XLMali"
date: null
added: '2026-12-21'
languages: [sr-Cyrl, ru]
translation_scope: full
original_path: _documents/originals/xm/xm.original.md
original_sha256: 89e9980b402fd1080b43614ed2d2ec1378a6bca48fe74f84167233754cebc9eb
sources:
  - https://huggingface.co/te-sla/XLMali
tags: [source, models, research]
translator: claude
---

# XLMali: карточка компактного энкодера

[Оригинал](xm.original.md) · [Источник](../../../_sources/xm.md)

> Примечание переводчика: перевод карточки модели на Hugging Face. Оригинал двуязычный: сербский текст на кириллице продублирован английским с тем же содержанием; здесь он переведён один раз. Декоративная HTML-вёрстка и CSS-стили (аватары, флаг, плашки) опущены. Базовая модель — FacebookAI/xlm-roberta-base. Три графика результатов оценки (mali-fm.png, mali-pr.png, mali-ds.png) в текстовый снимок не вошли; 21 декабря 2026 года они сохранены из репозитория в [_media/xm](../../../_media/README.md) и вставлены на свои места. Числовых подписей на графиках нет. Примеры кода в оригинале ссылаются на идентификатор te-sla/teslaXLM (а не XLMali) — оставлено как есть. Код не переводился.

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
- FacebookAI/xlm-roberta-base
```

## XLMali

Многоязычная модель, 279 миллионов параметров.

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

## Оценка XLMR-base-моделей для сербского языка

(Заголовок оригинала: «Евалуација XLMR-base модела за српски језик» / «Serbian XLMR-base models evaluation results».) Под заголовком в оригинале три графика. На них сравниваются только две модели: te-sla/XLMali и её основа xlm-roberta-base. Числовых подписей у столбцов нет, значения читаются только по шкале.

![Заполнение маски (fill-mask)](../../../_media/xm/xlmali-fm.png)

*Заполнение маски (fill-mask): наборы decko, mladic, vern-sr, vern-hr и среднее (avg). Шкала начинается с 0,42, а не с нуля, поэтому разница выглядит крупнее, чем есть. Файл mali-fm.png из репозитория te-sla/XLMali.*

![Распознавание пар (pair-recognition)](../../../_media/xm/xlmali-pr.png)

*Распознавание пар (pair-recognition): пары sr-sr и sr-hr и среднее. Шкала начинается с 0,70. Файл mali-pr.png.*

![Задачи классификации](../../../_media/xm/xlmali-ds.png)

*Задачи классификации: части речи, именованные сущности, тональность, эмоции, моральная оценка и среднее. Файл mali-ds.png.*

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
