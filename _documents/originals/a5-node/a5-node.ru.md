---
kind: translation
source_id: a5-node
source_card: _sources/a5-node.md
title: "A5: модульная проверка ИИ-систем"
original_title: "AI Audit and Assurance Assessment Architecture (A5)"
date: '2026-12-23'
added: '2027-01-01'
languages: [de, ru]
translation_scope: full
original_path: _documents/originals/a5-node/a5-node.original.md
original_sha256: 5763734233c62435b2aa78788a31fcb654d6ae29d6292bc406cececce5df3ae8
sources:
  - https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Kuenstliche-Intelligenz/A5/A5_node.html
tags: [source, security]
translator: claude
---

# A5: модульная проверка ИИ-систем

[Оригинал](a5-node.original.md) · [Источник](../../../_sources/a5-node.md)

> Примечание переводчика: переведено целиком с немецкого. Заголовок оригинала: «AI Audit and Assurance Assessment Architecture (A5)».

Версия 1.0 доступна с декабря 2026 года

Источник изображения: © Ainur / Adobe Stock

## Архитектура проверки систем ИИ

AI Audit and Assurance Assessment Architecture (A5) — основа, на которой BSI строит модульную и расширяемую архитектуру проверки систем ИИ. A5 адресован всем участникам цепочки создания стоимости в области ИИ, например тем, кто отвечает за разработку, эксплуатацию, надзор и закупки. A5 даёт им критерии и методику, чтобы системно и по единым правилам оценивать, насколько ИИ можно доверять.

## Зачем это нужно

Искусственный интеллект внедряют в реальную работу во всё новых областях. При этом ИИ заметно меняет все сферы государства, экономики и общества. Системы ИИ становятся всё распространённее и сложнее, и вместе с этим растут затраты на выполнение нормативных требований. Для безопасности информационных технологий особенно важно уметь подтвердить, что системе ИИ можно доверять. С учётом нынешних и будущих нормативных условий, например EU AI Act или Cyber Resilience Act, а также будущих минимальных стандартов, прежде всего для органов государственного управления, A5 задаёт рамки для цепочек создания технологий: с их помощью техническую надёжность и доверие («Trustworthiness») можно прослеживаемо передавать от звена к звену.

## Критерии A5 и методика проверки

Критерии A5 построены по структурным соглашениям библиотеки современного уровня техники (Stand-der-Technik-Bibliothek). Они публикуются и в виде документов, и в машиночитаемом формате OSCAL. Благодаря этому заинтересованные стороны могут встроить критерии в уже существующие цепочки инструментов на основе OSCAL, которые помогают соблюдать требования и проводить проверки. На данный момент BSI собрало и опубликовало в виде горизонтального базового модуля первые критерии A5: они рассчитаны на проверку, не зависящую от технологии и области применения. Доступна и методика проверки A5, в основу которой положена испытанная методика проверки C5 (Cloud Computing Compliance Criteria Catalogue). Методика проверки A5 опирается на признанный во всём мире стандарт аудита ISAE 3000. Через модуль эксплуатации «Облачная инфраструктура» A5 создаёт важную связь с C5. Руководство по A5 содержит справочную информацию и разъясняет ключевые понятия, концептуальные основы и общие взаимосвязи.

## Примечания

A5 разработан в рамках проекта BSI «AICRID — разработка критериев и методов проверки систем ИИ». В A5 учтены как содержательные выводы из различных национальных и международных стандартов, лучших практик и сводов правил, так и результаты других проектов BSI. BSI будет постоянно обновлять, расширять и испытывать A5 и тем самым отвечать на быстрые и сложные изменения в области ИИ. Чтобы обсуждать возникающие потребности, поддерживать и учитывать их, BSI планирует и другие способы привлечь заинтересованные стороны.

## Планы и благодарности

На этапе общественного обсуждения летом 2026 года специалисты прислали очень много положительных откликов и содержательных отзывов. Конструктивный обмен мнениями с сообществом продолжится и при дальнейшем развитии A5, чтобы обеспечить его качество и практическую пользу.

Некоторые комментарии и предложения по итогам последнего этапа обсуждения учесть пока не удалось. Их планируется учесть при дальнейшем развитии A5 с привязкой к теме и контексту.

## Контакты

Команда A5 будет рада вопросам и предложениям по адресу aisecurity@bsi.bund.de

## Документы

- [Скачать A5 — руководство (PDF)](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/KI/A5/A5_Leitfaden.pdf?__blob=publicationFile&v=3)
- [Скачать A5 — модуль эксплуатации «Облачная инфраструктура» (PDF)](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/KI/A5/A5_Betriebsmodul-Cloud-Infrastruktur.pdf?__blob=publicationFile&v=6)
- [Скачать A5 — горизонтальный базовый модуль по доверию (Trustworthiness) (PDF)](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/KI/A5/A5_Horizontales-Trustworthiness-Basismodul.pdf?__blob=publicationFile&v=6)
- [Скачать A5 — методика проверки (PDF)](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/KI/A5/A5-Pruefmethodik.pdf?__blob=publicationFile&v=5)

## Дополнительная информация

- [Репозиторий GitHub с библиотекой современного уровня техники BSI](https://www.github.com/BSI-Bund/Stand-der-Technik-Bibliothek)
- [Искусственный интеллект](https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Kuenstliche-Intelligenz/kuenstliche-intelligenz_node.html)

## Машиночитаемые документы

- [Скачать A5 — модуль эксплуатации «Облачная инфраструктура» — JSON (json)](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/KI/A5/A5_Betriebsmodul-Cloud-Infrastruktur_JSON.json?__blob=publicationFile&v=6)
- [Скачать A5 — горизонтальный базовый модуль по доверию (Trustworthiness) — JSON (json)](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/KI/A5/A5_Horizontales-Trustworthiness-Basismodul_JSON.json?__blob=publicationFile&v=5)

## Похожие темы

- [Каталог критериев для облачных сервисов ИИ — AIC4 ![](../../../_media/a5-node/fig01.svg)](https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Kuenstliche-Intelligenz/AIC4/aic4_node.html)
- [Биометрия как область применения ИИ ![](../../../_media/a5-node/fig02.svg)](https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Kuenstliche-Intelligenz/Biometrie/biometrie_node.html)
- [Дипфейки: опасности и меры противодействия ![](../../../_media/a5-node/fig03.svg)](https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Kuenstliche-Intelligenz/Deepfakes/deepfakes_node.html)
- [Тестирование больших языковых моделей в контексте кибербезопасности ![](../../../_media/a5-node/fig04.svg)](https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Kuenstliche-Intelligenz/LLM-Benchmarking/LLM-Benchmarking_node.html)

[Назад к разделу «Искусственный интеллект»](https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Kuenstliche-Intelligenz/kuenstliche-intelligenz_node.html)

**Короткий адрес:**

[https://www.bsi.bund.de/dok/A5](https://www.bsi.bund.de/dok/A5)
