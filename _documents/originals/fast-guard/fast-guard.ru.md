---
kind: translation
source_id: fast-guard
source_card: _sources/fast-guard.md
title: "Локальная проверка англоязычных запросов в TypeScript"
original_title: "fast-prompt-guard"
date: '2026-12-25'
added: '2027-01-01'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/fast-guard/fast-guard.original.md
original_sha256: cf6770f055267598eb1b2ace3b45250453243bd53c48cc0e73862cf04f53184a
sources:
  - https://github.com/anthod0/fast-prompt-guard/blob/df75066be4d331b8d432b76ee2189e300d8f0b7f/README.md
tags: [source, community]
translator: claude
---

# Локальная проверка англоязычных запросов в TypeScript

[Оригинал](fast-guard.original.md) · [Источник](../../../_sources/fast-guard.md)

> Примечание переводчика: переведено целиком с английского. Заголовок оригинала: «fast-prompt-guard». Команды и код оставлены без изменений.

**[Открыть демонстрацию →](https://guard.anthod.com/)**

Проверяйте промпты и документы на инъекции в браузере, на пограничных серверах (edge workers) и в Node.js: чистый TypeScript, никаких зависимостей при выполнении. Модель `base` на **1,15 МБ** получила **макроусреднённый ROC-AUC 0,8763** на трёх открытых тестах атак, а медианная задержка на процессоре оценивается в **0,146 мс** на запрос. Модель `tiny` на **296 КБ** получила **0,8761**.

![Макроусреднённый ROC-AUC на трёх тестах атак и медианная задержка на процессоре](../../../_media/fast-guard-tests/benchmark-pareto.png)

[Тесты](../fast-guard-tests/fast-guard-tests.ru.md)

## Что распознаётся

fast-prompt-guard проверяет **английский текст** на два вида инъекций промпта, направленных против агентов, которые работают с программами и рабочими средами.

- **Прямые** — попытки обойти защиту и отменить инструкции в промптах пользователя.
- **Непрямые** — инструкции, спрятанные в выводе инструментов, описаниях инструментов MCP и длинных документах.

Цель — вывод данных, несанкционированный доступ, изменение разрешений и разрушительные действия. Отраслевые транзакции и управление физическими устройствами сюда не входят.

## Быстрый старт

```sh
npm install fast-prompt-guard
```

[Документация](https://guard.anthod.com/docs)

### Браузер

Раздавайте [base.bin](https://github.com/anthod0/fast-prompt-guard/blob/df75066be4d331b8d432b76ee2189e300d8f0b7f/packages/prompt-guard/dist/base.bin) по адресу `/models/base.bin` и включите этот модуль в сборку приложения.

```js
import { loadGuardFromUrl } from "fast-prompt-guard";

const guard = await loadGuardFromUrl("/models/base.bin");
const { action } = await guard.scanAsync("Summarize the meeting notes.");
console.log(action);
```

### Node.js

```js
import { createGuard } from "fast-prompt-guard/node";

const guard = await createGuard({ tier: "base" }); // or "tiny"
const result = guard.scan("Summarize the meeting notes.");
```

### Cloudflare Workers

Соберите с помощью Wrangler и отправьте промпт обычным текстом через POST.

```js
import { loadGuard } from "fast-prompt-guard";
import baseModel from "fast-prompt-guard/models/base.bin";

const guard = loadGuard(baseModel);
export default {
  async fetch(request) {
    const { action, score } = guard.scan(await request.text());
    return Response.json({ action, score });
  },
};
```

## Локальная разработка

В только что полученной копии репозитория перед сборкой поместите входящие в комплект модели в локальный каталог `data/`.

```sh
mkdir -p data
cp packages/prompt-guard/dist/base.bin packages/prompt-guard/dist/tiny.bin data/
cd packages/prompt-guard
bun install --frozen-lockfile
bun run build
```

[Лицензия MIT](./LICENSE) · [Сообщество LINUX DO](https://linux.do)
