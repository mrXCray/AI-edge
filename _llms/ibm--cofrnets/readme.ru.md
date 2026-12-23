---
kind: translation
source_id: cofrrepo
source_card: _sources/cofrrepo.md
title: CoFrNets · русская версия README
added: '2026-12-19'
date: '2026-12-04'
date_kind: дата связанной публикации
languages:
- en
- ru
translation_scope: readme
original_path: _llms/ibm--cofrnets/readme.md
original_sha256: 029593240fd99a877ad1bcb76fa1b457cecf080f1105d077171f60198379d4e5
sources:
- https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/README.md
tags:
- research
- architecture
---

# CoFrNets · русская версия README

[Оригинальный README](readme.md) · [Карточка](index.md) · [Лицензия](LICENSE) · [Редакция IBM](https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/README.md)

Перевод с английского. Код, обозначения и библиографические записи сохранены. Ссылки на каталоги ведут в репозиторий авторов. Текст описывает среду IBM, команды приведены как документация.

## Обзор

CoFrNets — слои нейронной сети, построенные на цепных дробях. Реализация на PyTorch позволяет заменить слой прямого распространения. Для каждой цепочки достаточно максимум одного деления вместо отдельного деления на каждом уровне. Такие слои применимы и в генеративных архитектурах, включая трансформеры и смеси экспертов. Ими заменяют полносвязные блоки FFN и даже внимание. По оценке авторов, полученные модели конкурентоспособны и экономно используют параметры.

```python
import torch
from cofrnet import CoFrNet

net = CoFrNet(in_features=768, out_features=768, width=5, depth=5)
x = torch.randn(32, 768)
y = net(x)                        # x: (..., 768) -> y: (..., 768)
```

В проекте две части.

- [core](https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/core) содержит пакет `cofrnet`. Модуль `CoFrNet` реализует интерфейс PyTorch `nn.Module`.
- [examples](https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/examples) содержит интерактивный блокнот для функций одной переменной, табличные классификаторы и языковые модели CoFrGeNet. В последних заменены блоки MLP, внимания или оба сразу.

[Параметры и готовые конфигурации](https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/core/README.md) · [Интерактивный пример в Colab](https://colab.research.google.com/github/IBM/CoFrNets/blob/main/examples/univariate/univariate_variants.ipynb)

### Принцип работы

Для действительных чисел $a_1,\ldots,a_d$, называемых частными знаменателями, и числа $a_0$ цепная дробь имеет вид

$$
a_0+\cfrac{1}{a_1+\cfrac{1}{\ddots+\cfrac{1}{a_{d-1}+\cfrac{1}{a_d}}}}
$$

В CoFrNet берут $a_i=f(w_i x)$, где $x$ — вход, а $w_i$ — обучаемый вектор. Смещение включено в $x$. Функция $f$ может быть тождественной или иметь другой вид, например при спектральной параметризации. При прямом вычислении требуется $d$ делений. Эквивалентная запись через многочлены, называемые континуантами, использует сложения и умножения. В конце один континуант делят на другой. Именно это свойство использует реализация.

## Установка из репозитория

Нужны Python от 3.10 и PyTorch от 2.0. Последний устанавливается автоматически. Для управления пакетами применяется [uv](https://docs.astral.sh/uv/). Выберите установщик разработчика, Homebrew или pip. Для Windows авторы предлагают pip.

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```

```sh
brew install uv
```

```sh
pip install uv
```

Клонируйте репозиторий и установите `cofrnet` в виртуальное окружение.

```sh
git clone https://github.com/ibm/cofrnets.git
cd cofrnets
uv venv --python 3.12
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
uv pip install -e ./core
```

Рекомендуется Python 3.12. Для 3.11 или 3.10 замените значение параметра `--python`.

## Тесты

Из корня репозитория установите тестовые зависимости и запустите проверки.

```sh
uv pip install -e "./core[test]"
pytest core/tests
```

Часть проверок градиентов пропускается намеренно. В репараметризациях Гершгорина обучаемые частные числители не поддерживаются. При каждом запросе на включение изменений выполняются тесты, поиск секретов и проверка лицензионных заголовков.

## Примеры

**1. Функции одной переменной.** Интерактивный блокнот показывает поведение трёх вариантов CoFrNet на трёх функциях. В нём есть элементы управления параметрами. По данным авторов, на CPU требуется меньше минуты. Блокнот можно запустить в Colab или локально.

```sh
   uv pip install -r examples/univariate/requirements.txt
   cd examples/univariate
   jupyter lab univariate_variants.ipynb
   ```

**2. Табличная классификация.** На обучение классификатора по набору UCI уходит около минуты на CPU.

```sh
   uv pip install -r examples/tabular/requirements.txt
   cd examples/tabular
   python train.py --dataset=magic
   ```

**3. Языковое моделирование.** В трансформере можно заменить полносвязный блок, внимание или оба компонента. Код обучения nanoGPT применяется в двух масштабах. Для небольшой посимвольной модели на произведениях Шекспира достаточно CPU. Для модели на 124 млн параметров и корпуса OpenWebText нужны GPU.

```sh
   uv pip install -r examples/nanogpt/requirements.txt
   cd examples/nanogpt
   python data/shakespeare_char/prepare.py
   python train.py config/train_shakespeare_char_cofrnet.py --device=cpu --compile=False
   python sample.py --out_dir=out-shakespeare-char-cofrnet --device=cpu
   ```

**4. Свои модели.** После знакомства с примерами можно заменить слои прямого распространения в собственной сети или создать гибридную архитектуру, меняя лишь часть блоков. В каждом каталоге примеров есть README с параметрами и результатами.

## Исследования

- [CoFrGeNet и архитектуры на цепных дробях для генерации текста](https://openreview.net/forum?id=wjc6oz63WL), ICML 2026.
- [Слой на основе цепной дроби с затвором без расширения размерности](https://openreview.net/forum?id=csNiporPZm), NeurIPS 2026.
- [Spec-CoFrGeNet и устойчивая параметризация](https://arxiv.org/abs/2611.32041), препринт.

В ранней реализации [AIX360](https://github.com/Trusted-AI/AIX360) приходилось выполнять одно деление на уровень. Применение континуантов ограничивает число делений одним на цепочку, что улучшает быстродействие и устойчивость. Кроме языковых моделей разработчики испытали этот подход в диффузионных генераторах изображений.

## Цитирование

Авторы предлагают отметить проект на GitHub и при использовании сослаться на следующие работы.

```bibtex
@inproceedings{dhurandhar2026cofrgenet,
  author    = {Amit Dhurandhar and
               Vijil Chenthamarakshan and
               Dennis Wei and
               Tejaswini Pedapati and
               Karthikeyan Natesan Ramamurthy and
               Rahul Nair},
  title     = {CoFrGeNet: Continued Fraction Architectures for Language Generation},
  booktitle = {Proceedings of the 43rd International Conference on Machine Learning},
  year      = {2026},
  url       = {https://openreview.net/forum?id=wjc6oz63WL}
}

@inproceedings{dhurandhar2026nonexpanding,
  author    = {Amit Dhurandhar and
               Vijil Chenthamarakshan and
               Karthikeyan Natesan Ramamurthy and
               Dennis Wei and
               Rahul Nair},
  title     = {Non-Expanding Gated Continued Fraction Architecture for Feedforward Layers in Language Models},
  booktitle = {Advances in Neural Information Processing Systems},
  year      = {2026},
  url       = {https://openreview.net/forum?id=csNiporPZm}
}

@misc{pal2026speccofrnet,
  author    = {Soumyadeep Pal and
               Amit Dhurandhar and
               Vijil Chenthamarakshan and
               Dennis Wei and
               Karthikeyan Natesan Ramamurthy},
  title     = {Spec-CoFrGeNet: Reparametrizing Continued Fraction Networks for Stable and Accurate Training},
  note      = {arXiv:2611.32041},
  year      = {2026},
  url       = {https://arxiv.org/abs/2611.32041}
}
```

## Лицензия и участие в проекте

Код распространяется по [Apache 2.0](LICENSE). Исключение — каталог [examples/nanogpt](https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/examples/nanogpt), адаптированный из [nanoGPT](https://github.com/karpathy/nanoGPT) и сохранивший лицензию MIT, © 2022 Andrej Karpathy. В файлах Python под лицензией Apache указан идентификатор SPDX.

Вклад в проект приветствуется. Для вкладов в репозиторий IBM авторы просят оформлять подтверждение `git commit -s` в соответствии с [Developer Certificate of Origin](https://developercertificate.org). [Правила участия](https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/CONTRIBUTING.md) описывают подготовку окружения, тесты, предварительные проверки и отправку изменений. Соблюдайте [кодекс поведения](https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/CODE_OF_CONDUCT.md). Сведения об уязвимостях направляйте по [инструкции безопасности](https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/SECURITY.md), избегая открытой публикации. Обсудить идеи можно в [Discussions](https://github.com/IBM/CoFrNets/discussions), сообщить об ошибке или предложить помощь — в [Issues](https://github.com/IBM/CoFrNets/issues).

IBM создала CoFrNets, чтобы расширить сообщество исследователей архитектур на цепных дробях.
