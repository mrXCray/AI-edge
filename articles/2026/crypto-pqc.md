---
kind: article
title: 'Модели нашли слабые места в шифровании, АНБ просит ускорить постквантовый переход'
added: '2026-12-25'
date: '2026-12-05'
date_kind: совместное заявление
sources:
- https://openai.com/index/joint-statement-recent-advances-cryptography/
- https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
- https://cyberscoop.com/nsa-post-quantum-cryptography-advisory/
- https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography
- https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research
- https://blog.trailofbits.com/2026/12/01/answering-your-questions-about-anthropics-lattice-cryptography-results/
languages:
- en
tags:
- security
- governance
- research
models: []
related:
- articles/2026/pretraining-limits.md
- articles/2026/ncsc-step.md
- articles/2026/nspm-19.md
- articles/2026/signal-proof.md
text_type: original_analysis_ru
---

# Модели нашли слабые места в шифровании, АНБ просит ускорить постквантовый переход

2026-12-05 · совместное заявление · [2026-W49](../../weeks/2026-W49.md) · [Безопасность и управление рисками](../../topics/05.md) · [Корпоративные продукты и ИТ](../../topics/06.md)

<!-- read -->
> **Читать полностью**
>
> - [Совместное заявление OpenAI и Anthropic о последних достижениях в криптографии](../../_documents/originals/joint-crypto/joint-crypto.ru.md) · перевод с английского · 2 мин · [оригинал](../../_documents/originals/joint-crypto/joint-crypto.original.md)
> - [АНБ рекомендует немедленно переходить на постквантовую криптографию для защиты систем национальной безопасности](../../_documents/originals/nsa-press/nsa-press.ru.md) · перевод с английского · 3 мин · [оригинал](../../_documents/originals/nsa-press/nsa-press.original.md)
> - [АНБ призывает быстрее переходить на квантово-устойчивое шифрование](../../_documents/originals/nsa-cyberscoop/nsa-cyberscoop.ru.md) · перевод с английского · 4 мин · [оригинал](../../_documents/originals/nsa-cyberscoop/nsa-cyberscoop.original.md)
> - [NCSC призывает срочно заняться переходом на постквантовую криптографию](../../_documents/originals/ncsc-pqc/ncsc-pqc.ru.md) · перевод с английского · 2 мин · [оригинал](../../_documents/originals/ncsc-pqc/ncsc-pqc.original.md)
> - [Заявление NCSC о недавних исследованиях постквантовой криптографии](../../_documents/originals/ncsc-lattice/ncsc-lattice.ru.md) · перевод с английского · 2 мин · [оригинал](../../_documents/originals/ncsc-lattice/ncsc-lattice.original.md)
> - [Отвечаем на ваши вопросы о результатах Anthropic в решёточной криптографии](../../_documents/originals/tob-lattice/tob-lattice.ru.md) · перевод с английского · 8 мин · [оригинал](../../_documents/originals/tob-lattice/tob-lattice.original.md)
<!-- /read -->

OpenAI и Anthropic независимо друг от друга обнаружили, что ещё не выпущенные модели находят слабости в криптографии, которая защищает интернет. Подробности компании не раскрывают, но сами переезжают на постквантовые алгоритмы к середине 2027 года вместо нескольких лет. АНБ США просит о том же владельцев государственных систем.

## Что произошло

За одну неделю вышли две разные новости, и их легко перепутать.

**Решётки.** 30 ноября Anthropic опубликовала четыре статьи, полученные с помощью модели. Одна описывает квантовый алгоритм против задач, на которых стоят новые стандарты ML-KEM и ML-DSA. Trail of Bits [объясняет](../../_documents/originals/tob-lattice/tob-lattice.ru.md): выигрыш появляется только при огромных размерах, а развёрнутые системы используют степени 256, 512 и 1024.

**Действующая криптография.** 2 декабря АНБ выпустило [рекомендацию](../../_documents/originals/nsa-press/nsa-press.ru.md) немедленно ускорить переход на постквантовые алгоритмы. Причина — находки разработчиков моделей, которые затрагивают часть используемых сейчас систем. 5 декабря OpenAI и Anthropic [подтвердили](../../_documents/originals/joint-crypto/joint-crypto.ru.md): слабости лежат в самой математике, существовали всегда и не касаются постквантовых стандартов NIST. С решётками они не связаны.

## Цифры и условия

| Кто | Срок или действие |
| --- | --- |
| OpenAI и Anthropic | перенос своих систем в первой половине 2027 года, важнейшие раньше |
| Новые закупки для систем нацбезопасности США | только постквантовые алгоритмы с 1 января 2027 года |
| Гражданские ведомства США | завершение к 2030 году, прежде был 2035-й |
| Google | внутренний срок 2029 год |
| NCSC, Великобритания | самые важные системы к 1 января 2031 года |

Американские сроки приводит [CyberScoop](../../_documents/originals/nsa-cyberscoop/nsa-cyberscoop.ru.md), британский — [NCSC](../../_documents/originals/ncsc-pqc/ncsc-pqc.ru.md).

Насколько далека атака на решётки от практики, видно по [оценке Trail of Bits](../../_documents/originals/tob-lattice/tob-lattice.ru.md): ей нужно больше 2<sup>1000</sup> операций. Лучшей квантовой атаке на эллиптические кривые хватает примерно 2<sup>20</sup>.

## Границы доказанного

Какие именно алгоритмы ослаблены и насколько, неизвестно. Компании прямо пишут, что не публикуют ни методы, ни точные сроки открытий. Проверить их слова со стороны нельзя: остаётся косвенное подтверждение в виде рекомендации АНБ и заявления АНБ, CISA и управления национального директора по кибербезопасности. Там сказано, что «немедленной и повсеместной угрозы» нет.

По решёткам картина яснее, потому что статьи открыты. [NCSC](../../_documents/originals/ncsc-lattice/ncsc-lattice.ru.md) не меняет советов и называет ресурсы для атаки недостижимыми для любого реалистичного компьютера. Сама Anthropic признаёт, что её уверенность в математике двух стандартов в долгой перспективе немного снизилась ([CyberScoop](../../_documents/originals/nsa-cyberscoop/nsa-cyberscoop.ru.md)). NIST к моменту разбора Trail of Bits не высказался.

Полный текст рекомендации АНБ нам недоступен: сервер отдаёт 403. Мы опираемся на пресс-релиз и пересказ в прессе.

## Что проверить

Для CISO главный вывод — не выбор алгоритма, а возможность его заменить:

- составьте реестр: где используются RSA и эллиптические кривые, какие библиотеки, сертификаты, подписи прошивок и корни доверия от них зависят;
- отдельно отметьте оборудование, в котором алгоритм нельзя обновить, и заложите его замену в закупки;
- переведите внешние соединения на TLS 1.3 с постквантовым профилем и измерьте долю клиентов, которые его поддерживают;
- запросите у облачных поставщиков даты перехода и сравните их со своими сроками;
- определите данные, которые останутся секретными через десять лет: их уже сейчас могут записывать, чтобы расшифровать позже.

Не меняйте ML-KEM и ML-DSA на что-то другое в спешке. По оценке Trail of Bits, ошибка при срочной замене опаснее самой атаки.

## Связанные материалы

- [Anthropic закроет следующему Opus работу над предобучением языковых моделей](pretraining-limits.md)
- [NCSC просит пересмотреть все оценки киберрисков, сделанные в 2025 году и раньше](ncsc-step.md)
- [Меморандум NSPM-19 даёт ведомствам США 30 дней, чтобы найти всё, что видно из интернета](nspm-19.md)
- [ИИ за четыре недели доказал правильность кода Signal, а людям осталось проверить один процент](signal-proof.md)

## Источники

- [OpenAI, Anthropic](../../_sources/joint-crypto.md) · [OpenAI и Anthropic: общее заявление о слабостях в криптографии](https://openai.com/index/joint-statement-recent-advances-cryptography/)
- [NSA](../../_sources/nsa-press.md) · [АНБ США советует немедленно переходить на постквантовую криптографию](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
- [Greg Otto · CyberScoop](../../_sources/nsa-cyberscoop.md) · [CyberScoop: АНБ США торопит с переходом на постквантовое шифрование](https://cyberscoop.com/nsa-post-quantum-cryptography-advisory/)
- [NCSC UK](../../_sources/ncsc-pqc.md) · [NCSC: переход на постквантовую криптографию нельзя откладывать](https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography)
- [NCSC UK](../../_sources/ncsc-lattice.md) · [NCSC о новых работах против решёточной криптографии](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)
- [Trail of Bits](../../_sources/tob-lattice.md) · [Trail of Bits отвечает на вопросы о решёточных работах Anthropic](https://blog.trailofbits.com/2026/12/01/answering-your-questions-about-anthropics-lattice-cryptography-results/)

<!-- local-sources -->
## Локальные копии источников

- [OpenAI и Anthropic: общее заявление о слабостях в криптографии](../../_documents/originals/joint-crypto/joint-crypto.original.md) · Снимок страницы · [Перевод](../../_documents/originals/joint-crypto/joint-crypto.ru.md) · [openai.com](../../_sources/openai.com.md)
- [АНБ США советует немедленно переходить на постквантовую криптографию](../../_documents/originals/nsa-press/nsa-press.original.md) · Снимок страницы · [Перевод](../../_documents/originals/nsa-press/nsa-press.ru.md) · [www.nsa.gov](../../_sources/www.nsa.gov.md)
- [CyberScoop: АНБ США торопит с переходом на постквантовое шифрование](../../_documents/originals/nsa-cyberscoop/nsa-cyberscoop.original.md) · Снимок страницы · [Перевод](../../_documents/originals/nsa-cyberscoop/nsa-cyberscoop.ru.md) · [cyberscoop.com](../../_sources/cyberscoop.com.md)
- [NCSC: переход на постквантовую криптографию нельзя откладывать](../../_documents/originals/ncsc-pqc/ncsc-pqc.original.md) · Снимок страницы · [Перевод](../../_documents/originals/ncsc-pqc/ncsc-pqc.ru.md) · [www.ncsc.gov.uk](../../_sources/www.ncsc.gov.uk.md)
- [NCSC о новых работах против решёточной криптографии](../../_documents/originals/ncsc-lattice/ncsc-lattice.original.md) · Снимок страницы · [Перевод](../../_documents/originals/ncsc-lattice/ncsc-lattice.ru.md) · [www.ncsc.gov.uk](../../_sources/www.ncsc.gov.uk.md)
- [Trail of Bits отвечает на вопросы о решёточных работах Anthropic](../../_documents/originals/tob-lattice/tob-lattice.original.md) · Снимок страницы · [Перевод](../../_documents/originals/tob-lattice/tob-lattice.ru.md) · [blog.trailofbits.com](../../_sources/blog.trailofbits.com.md)
<!-- /local-sources -->
