---
kind: translation
source_id: oxmcp
source_card: _sources/oxmcp.md
title: "Как открыть инструменты MCP через файловую систему"
original_title: "OxMCP"
date: '2026-12-27'
added: '2027-01-01'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/oxmcp/oxmcp.original.md
original_sha256: 3cad8be6c569c592945b310e349013ae612f5134d63c6c8d7f70ead55b26d359
sources:
  - https://github.com/anatolykoptev/oxmcp/blob/c279ad0c122f29d7d69d3c6f4855fbf926e00780/README.md
tags: [source, community]
translator: claude
---

# Как открыть инструменты MCP через файловую систему

[Оригинал](oxmcp.original.md) · [Источник](../../../_sources/oxmcp.md)

> Примечание переводчика: переведено целиком с английского. Команды и код оставлены без изменений. Внутренние ссылки страницы ведут на заголовки оригинала и в переводе не срабатывают.

<!-- Изменено в OxMCP. -->
<p align="center">
  <a href="https://oxfound.com/products/oxmcp">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://github.com/anatolykoptev/oxmcp/blob/c279ad0c122f29d7d69d3c6f4855fbf926e00780/docs/images/oxmcp-header-dark.png">
      <img src="../../../_media/oxmcp/oxmcp-header-light.png" width="310" alt="OxFoundry / OxMCP">
    </picture>
  </a>
</p>

<h1 align="center">Инструменты MCP в папке</h1>

<p align="center">
  Дайте Claude Code, Codex или своей командной оболочке папку с инструментами.<br>
  Запустите команду и отфильтруйте результат, прежде чем он попадёт в чат.
</p>

<p align="center">
  <a href="#try-it"><strong>Попробовать</strong></a> ·
  <a href="https://github.com/anatolykoptev/oxmcp/releases/latest">Скачать последнюю версию</a> ·
  <a href="#benchmarks">Тесты</a> ·
  <a href="#install">Установка</a> ·
  <a href="https://github.com/anatolykoptev/oxmcp/blob/main/docs/INDEX.md">Документация</a> ·
  <a href="#security-model">Безопасность</a>
</p>

<p align="center">
  <img src="../../../_media/oxmcp/oxmcp-docs-route.png" width="350" alt="Поиск руководства по платежам запускает Docs. GitHub и база данных остаются без дела.">
  <img src="../../../_media/oxmcp/oxmcp-discovery.png" width="350" alt="Поиск инструмента среди 300 занял 32 502 токена при загрузке всех описаний и 1 043 — при поиске и одной странице справки.">
</p>

Попросите руководство по платежам — и запустится только сервер документации. Если каталог сохранён, ваш помощник может просматривать любую папку, пока остальные серверы простаивают. В нашем [тесте с 300 инструментами](#benchmarks) поиск одного инструмента занял **на 97% меньше токенов**, чем загрузка всех описаний.

**[OxMCP v0.5.0](https://github.com/anatolykoptev/oxmcp/releases/tag/v0.5.0)** добавляет `--progressive-start` на macOS. Инструментом можно пользоваться, как только он готов, пока остальной каталог ещё загружается. А ещё можно [держать соединение открытым для повторных вызовов](https://github.com/anatolykoptev/oxmcp/blob/main/docs/macos.md#repeated-calls-to-one-tool).

## Попробуйте

Найдём три ссылки в документации OpenAI. Пример использует Homebrew на macOS или Linux и пустую папку `~/mcp`. На Linux нужен ещё FUSE 3. Другие случаи описаны в [вариантах установки](#install).

```sh
brew install anatolykoptev/ox/oxmcp jq
mkdir -p ~/mcp
oxmcp mount https://developers.openai.com/mcp ~/mcp
```

Не размонтируйте папку. Во втором терминале посмотрите, какие инструменты доступны, и проверьте аргументы одного из них.

```sh
ls ~/mcp/tools
~/mcp/tools/search_openai_docs --help
```

Запустите поиск и оставьте только адреса. До терминала доходят одни ссылки.

```sh
~/mcp/tools/search_openai_docs --query 'Responses API streaming' --limit=3 \
  | jq -r '.hits[].url'
```

Чтобы прочитать первые строки руководства, запустите инструмент загрузки по его пути.

```sh
~/mcp/tools/fetch_openai_doc --url https://developers.openai.com/api/docs/guides/streaming-responses | head -3
```

Чтобы размонтировать папку, нажмите Ctrl+C в первом терминале на macOS или выполните `fusermount3 -u ~/mcp` на Linux. Если хотите пользоваться папкой и дальше, оставьте её смонтированной и укажите агенту путь в инструкциях проекта. [Настройка Claude Code или Codex](https://github.com/anatolykoptev/oxmcp/blob/main/docs/macos.md#claude-code-and-codex).

## Тесты

Мы дали клиенту на macOS **100 имитированных локальных серверов с 300 инструментами** и попросили выполнить один поиск. С сохранённым каталогом OxMCP запустил один сервер, остальные 99 простаивали.

| Что измеряли | Запуск всех серверов | OxMCP с сохранённым каталогом |
| --- | ---: | ---: |
| Токены на поиск инструмента | 32 502 | **1 043** |
| Время до первого верного результата | 4,06 с | **221 мс** |
| Память активных процессов | 2 697 МиБ | **51 МиБ** |

Для поиска инструмента мы сравнили полный список описаний с поиском и одной страницей справки. Общее число токенов в разговоре зависит от клиента и задачи.

<details>
<summary>Как мы измеряли запуск и память</summary>

Каждый вариант мы прогнали три раза на Mac с процессором Apple в GitHub Actions и взяли медиану. В тесте на время было заранее известно, какой инструмент вызывать; отсчёт включал подготовку и шёл до первого верного ответа. Объём текста для поиска инструмента мы измерили отдельно с помощью `o200k_base`. Модель в тесте на время не запускалась.

С пустым каталогом OxMCP выдал первый результат за 3,95 секунды. Прямой запуск одного только нужного сервера занял 106 мс. Сохранённый каталог оставляет все 300 инструментов видимыми между сеансами.

Память — это сумма резидентных размеров процессов инструментов после вызовов, включая вспомогательный процесс OxMCP. Общие страницы могут учитываться больше одного раза.

[Прогон GitHub Actions, 24 декабря 2026 года](https://github.com/anatolykoptev/oxmcp/actions/runs/51544173043) · [Сценарий проверки на испытанной версии](https://github.com/anatolykoptev/oxmcp/blob/9de131f0d7eeab91a74316ef97ddb31f8ae37613/.github/workflows/candidate-verify.yml)

</details>

[Графики для 10, 50 и 100 серверов](https://oxfound.com/blog/oxmcp-100-servers) · [Сравнение поиска по папке с отложенным поиском инструментов](https://github.com/anatolykoptev/oxmcp/issues/35)

<a id="why-files-not-schemas"></a>

## Как устроена папка

- **Найдите инструмент.** Выполните `~/mcp/search --tools streaming`, затем прочитайте `--help` одной команды. Если путь известен, запускайте её сразу.
- **Одно монтирование на всех.** Одним и тем же монтированием могут пользоваться несколько сеансов оболочки или агентов. [Дайте каждому серверу свой каталог](#quick-start).
- **Пусть простаивающие серверы останавливаются.** Для локальных серверов stdio, которые можно перезапускать, задайте `--idle-timeout 120` — и они остановятся после двух минут бездействия. Следующий вызов снова их запустит. По умолчанию они продолжают работать.
- **Большие ответы остаются на диске.** OxMCP сохраняет объёмные результаты в файл. [Ищите в сохранённом результате](#search-a-saved-result), не повторяя вызов.

### Что происходит, когда инструмент меняется?

Первое монтирование записывает каталог. При следующем сохранённые имена можно просматривать ещё до запуска сервера. При обычном монтировании с кешем первый вызов может завершиться раньше, чем OxMCP проверит каталог в фоне.

Выполните `cat ~/mcp/status`, чтобы проверить каждый сервер. Если там написано `catalog changed: remount to apply`, перемонтируйте папку, чтобы получить новые описания. В списке каталога видны сохранённые имена инструментов. Для инструментов, которые могут менять данные, [ограничьте разрешённые вызовы](#security-model). Подробнее: [как обновляется каталог](https://github.com/anatolykoptev/oxmcp/blob/main/docs/linux.md#mount-multiple-servers) и [когда монтирования только для чтения проверяют описания инструментов](https://github.com/anatolykoptev/oxmcp/blob/main/docs/macos.md#share-a-read-only-group-across-local-mcp-clients).

## Возможности

- **Команды оболочки.** Передавайте флаги или JSON, в том числе объект JSON через stdin. `--pretty` добавляет в JSON отступы. Успешный вывод больше 16 КиБ по умолчанию уходит в файл. В предпросмотре показаны путь к файлу, его размер и первый 1 КиБ. Полный вывод даёт `--spill=false`. Изображения и аудио сохраняются файлами.
- **Ресурсы и навыки.** Читайте их через `cat`, `grep` или свой редактор. Ищите по именам и описаниям: `~/mcp/search 'streaming'`.
- **HTTP и stdio.** Объединяйте удалённые серверы и локальные команды в одном монтировании. Если сервер не отдал список инструментов, он может повторить попытку, а исправные серверы остаются доступны.
- **Фоновые службы.** Используйте LaunchAgent на macOS или пользовательскую службу systemd на Linux. На macOS работает встроенный клиент NFS: не нужны ни расширение ядра, ни права администратора.

## Установка

**Homebrew** (macOS и Linux):

```sh
brew install anatolykoptev/ox/oxmcp
```

Если Homebrew попросит доверять репозиторию (tap), сначала просмотрите [формулу](https://github.com/anatolykoptev/homebrew-ox/blob/main/Formula/oxmcp.rb). Чтобы доверять только этой формуле, выполните следующую команду.

```sh
brew trust --formula anatolykoptev/ox/oxmcp
```

**[Архивы выпусков](https://github.com/anatolykoptev/oxmcp/releases/latest)** содержат оба исполняемых файла для macOS и Linux. Пример рассчитан на процессоры Apple. Для другой платформы присвойте `t` значение `x86_64-apple-darwin`, `aarch64-unknown-linux-gnu` или `x86_64-unknown-linux-gnu`.

```sh
v=$(curl -fsSL https://api.github.com/repos/anatolykoptev/oxmcp/releases/latest | sed -n 's/.*"tag_name": *"v\([^"]*\)".*/\1/p')
t=aarch64-apple-darwin
curl -fsSLO https://github.com/anatolykoptev/oxmcp/releases/download/v$v/oxmcp-$v-$t.tar.gz
tar -xzf oxmcp-$v-$t.tar.gz
./oxmcp-$v-$t/oxmcp --version
```

Держите `oxmcp` и `oxmcp-tool` в одном каталоге. `curl` не ставит на архив для macOS отметку карантина; если архив скачан браузером, сначала выполните `xattr -d com.apple.quarantine oxmcp oxmcp-tool`. На странице [Releases](https://github.com/anatolykoptev/oxmcp/releases) есть все архивы с файлами `.sha256`.

**npm** (скачивает подходящий архив выпуска и проверяет его SHA-256): `npm i -g oxmcp`.

**crates.io**: `cargo install oxmcp oxmcp-tool` (на macOS нужны оба исполняемых файла, на Linux достаточно одного `oxmcp`).

**Из исходного кода** со стабильной версией Rust: `cargo build --workspace --locked --release`.

Платформы:

- **macOS** 26 и новее — через встроенный клиент NFS.
- **Linux** — через FUSE (нужен `fusermount3`) или через общий ресурс virtio-fs для гостевой виртуальной машины.
- **Windows** (экспериментально) — через нативное монтирование [WinFsp](https://winfsp.dev/), сборка из исходного кода ([состояние](https://github.com/anatolykoptev/oxmcp/blob/main/docs/windows.md)).

## Быстрый старт

Для одного сервера [попробуйте пример с документацией](#try-it). Чтобы работать с несколькими серверами, дайте каждому имя в одном и том же монтировании. Замените внутренний адрес и путь к токену своими.

```sh
mkdir -p ~/mcp
oxmcp mount ~/mcp \
  --server docs https://developers.openai.com/mcp --read-only-tools \
  --server internal https://mcp.example.com/mcp --bearer-token-file ~/.config/oxmcp/internal.token --deny-tool 'delete_*'
```

После этого инструменты появятся как `~/mcp/docs/tools/...` и `~/mcp/internal/tools/...`. Файл токена должен быть обычным файлом, доступным только вам, например с правами `0600`.

<details>
<summary>Запуск монтирования при входе в систему на macOS</summary>

**Держите папку смонтированной на macOS** с помощью LaunchAgent. Он перезапускает монтирование после сбоя и запускает его при входе в систему:

```sh
mkdir -p ~/.local/share/oxmcp ~/Library/LaunchAgents
cat > ~/Library/LaunchAgents/run.oxmcp.mount.plist <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>run.oxmcp.mount</string>
  <key>ProgramArguments</key>
  <array>
    <string>$(command -v oxmcp)</string>
    <string>mount</string>
    <string>$HOME/.local/share/oxmcp/mnt</string>
    <string>--server</string><string>docs</string><string>https://developers.openai.com/mcp</string>
  </array>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><dict><key>SuccessfulExit</key><false/></dict>
</dict>
</plist>
EOF
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/run.oxmcp.mount.plist
```

Остановить: `launchctl bootout gui/$(id -u)/run.oxmcp.mount`. Подробности по платформам: [Linux](https://github.com/anatolykoptev/oxmcp/blob/main/docs/linux.md), [macOS](https://github.com/anatolykoptev/oxmcp/blob/main/docs/macos.md), [Windows](https://github.com/anatolykoptev/oxmcp/blob/main/docs/windows.md).

</details>

## Поиск в сохранённом результате

Когда инструмент сохраняет большой текстовый ответ, передайте напечатанный путь к файлу в `oxmcp result-search`. Например, чтобы найти сообщения о тайм-аутах в сохранённом журнале, присвойте `file` этот путь и выполните

```sh
oxmcp result-search "$file" upstream timeout
```

Поиск идёт локально. По умолчанию он возвращает до 20 строк, где есть все искомые слова, и их число по всему файлу. Если ни одна строка не подошла, после сводки идут до трёх отрывков по BM25 — там, где это поддерживается. Такие отрывки могут совпадать с запросом лишь частично. Файлы больше 32 МиБ обрабатываются потоком и только точным поиском. Прежде чем считать показанные строки полным списком, проверьте их число и отметку об усечении.

Если нужны только точные совпадения строк, используйте `--literal` (20 строк) или задайте число через `--limit 5`. В сеансе не указывайте ни `limit`, ни `bm25`, чтобы выбор был автоматическим. Чтобы получить точные совпадения строк, задайте `"bm25":false` или укажите вместе со словами только предел.

<details>
<summary>Ранжирование, пределы и повторные поиски</summary>

Точный поиск находит строки, где есть все слова в любом порядке. Первой стоит точная фраза, затем остальные совпадения в порядке файла. В сводке подсчитаны подходящие строки по всему файлу, даже если показаны лишь некоторые. Из длинных строк показан отрывок. Чтобы посчитать отдельные записи в компактном JSON, используйте парсер JSON.

Команда `oxmcp result-search --bm25 "$file" upstream timeout` ранжирует отрывки, когда слова могут стоять в разных строках. Отрывок может совпасть по любому слову запроса, в том числе по слову из заголовка Markdown. Команда печатает три лучших отрывка с диапазонами строк. Их число меняет `--limit`. Этот режим принимает файлы UTF-8 до 32 МиБ, до 131072 отрывков и до 64 разных слов запроса. При каждом запросе он просматривает снимок файла и не сохраняет индекс. В сеансе отправьте `{"bm25":true,"terms":["upstream","timeout"]}`, чтобы получить ранжирование для одного запроса.

Для повторных точных поисков запустите `oxmcp result-search --session "$file"` и отправляйте по одному объекту JSON на строку, например `{"terms":["upstream","timeout"],"limit":5}`. Читайте по одному ответу JSON на строку. Прежде чем читать `result` или `error`, проверьте `ok`. Первый запрос просматривает снимок файла в памяти. Следующий запрос со словом не короче трёх байт после перевода в нижний регистр строит индекс триграмм, если тот укладывается в пределы памяти. Если 60 секунд не было полного запроса, сеанс удаляет индекс и начинает следующий поиск с просмотра. Исходный снимок он хранит, пока не закроется stdin. Чтобы увидеть изменения файла, перезапустите сеанс. Для файлов больше 32 МиБ используйте разовую команду.

На macOS можно [подключить Claude Code или Codex](https://github.com/anatolykoptev/oxmcp/blob/c279ad0c122f29d7d69d3c6f4855fbf926e00780/docs/macos.md#claude-code-and-codex) к одному смонтированному инструменту или [держать открытым один вспомогательный процесс](https://github.com/anatolykoptev/oxmcp/blob/c279ad0c122f29d7d69d3c6f4855fbf926e00780/docs/macos.md#repeated-calls-to-one-tool) из собственного приложения.

</details>

## Загрузка инструкций stdio по требованию

На macOS и Linux клиент, который откладывает загрузку схем инструментов, может запустить локальный сервер через `oxmcp defer SHA256 REMINDER -- PROGRAM [ARG ...]`. Просмотрите инструкции сервера и возьмите SHA-256 в нижнем регистре от точного раскодированного текста UTF-8, включая переводы строк в конце. Важнейшие ограничения безопасности поместите в напоминание в кавычках. Оба аргумента — открытые сведения о процессе. Не помещайте в них секреты.

Если ответ на `initialize` или `server/discover` соответствует хешу и в нём есть поддержка инструментов, клиент видит напоминание и просьбу сначала прочитать `oxmcp_guide`. Этот инструмент только для чтения возвращает исходный текст из памяти, не обращаясь к серверу. Поставьте эту команду снаружи отложенного запуска (lazy launcher), чтобы сохранить его путь поиска по кешу. Изменённое или отсутствующее руководство передаётся без изменений. Имя `oxmcp_guide` зарезервировано, пока действует отложенная загрузка. При совпадении имён соединение прекращается с диагностическим сообщением. Если сервер перестал читать и запись в его входной канал не продвигается пять секунд, ретранслятор останавливает сервер. Этот предел не ограничивает время, за которое инструмент может ответить.

В этом режиме указанная программа запускается напрямую. Он не монтирует файловую систему, не применяет правила монтирования и не следит за тем, чтобы клиент прочитал руководство. Используйте его только для доверенных локальных команд запуска и для клиентов, у которых есть доступ к руководству. Для клиентов, которые уже сокращают инструкции или требуют их заранее, оставьте обычные настройки запуска. Чтобы вернуться назад, восстановите исходную программу и аргументы и переподключите клиент.

## Параметры монтирования

`oxmcp mount --help` печатает полный список. Основные параметры:

| Параметр | Что делает |
| --- | --- |
| `--server NAME URI` | Монтирует несколько серверов в одно монтирование; каждый получает каталог `NAME/`. |
| `--command PROGRAM [ARGS...]` | Запускает локальный сервер для адреса `stdio://` в форме с именами. Форма для одного сервера — `stdio:// MOUNTPOINT -- PROGRAM [ARGS...]`. |
| `--resource URI` | Монтирует конкретный ресурс из шаблона или адрес, которого нет в списке. |
| `--request-timeout SECONDS` | Предельный срок каждого чтения ресурса и вызова инструмента, включая ожидание запуска сервера при первом обращении. По умолчанию 5, не больше 3600. Можно задать и для отдельного именованного сервера. |
| `--release-after-discovery` | При положительном `--idle-timeout` одновременно опрашивает до восьми подходящих серверов stdio и отпускает их после сохранения каталогов. Первое обращение перезапускает сервер и заново сверяет каталог. Используйте только с серверами, которые можно перезапускать и которые не хранят состояние. |
| `--cache-dir DIR` | Хранит каталог каждого сервера в DIR. Сервер с сохранённым каталогом монтируется из него без запуска и запускается при первом вызове инструмента или чтении ресурса. Без этого параметра монтирование использует каталог кеша операционной системы. |
| `--idle-timeout SECONDS` | Останавливает сервер stdio, запущенный монтированием, если в течение этого времени не было вызовов инструментов и чтений ресурсов; следующий вызов запускает его снова. По умолчанию 0 (никогда), не больше 86400. Можно задать и для отдельного именованного сервера stdio. |
| `--bearer-token-file PATH` | При каждом запросе читает токен сервера HTTP из закрытого файла (Linux, macOS). |
| `--bearer-token-command PROGRAM` | Получает токен от программы; обновляет его по истечении срока и после HTTP 401. |
| `--bearer-token-env VAR` | Читает токен из переменной окружения (форма с именами). Если параметров токена нет, одиночный сервер использует `OXMCP_BEARER_TOKEN`. |
| `--allow-tool PATTERN`, `--deny-tool PATTERN` | Монтирует только подходящие инструменты или скрывает подходящие. Запрет важнее. Можно повторять. |
| `--read-only-tools` | Монтирует только те инструменты, которые сервер пометил `readOnlyHint`. |
| `--policy-command PROGRAM`, `--policy-timeout SECONDS` | Спрашивает у программы, разрешить или запретить каждый вызов инструмента. |

На macOS повторяйте `--share-user USER` или `--share-group GROUP` сразу после `mount`, чтобы читать папку и запускать её инструменты могли несколько локальных пользователей. Каждый параметр принимает локальное имя или числовой идентификатор. Вызовы инструментов подчиняются правилам монтирования, а токены остаются в процессе, который выполнил монтирование. Пользователям с общим доступом нужны право проходить через родительские каталоги точки монтирования и право запускать установленную программу `oxmcp-tool`.

**Устаревшие написания.** `--tool-timeout` и `--exclude-tool` — другие имена для `--request-timeout` и `--deny-tool`, а `MCPFS_BEARER_TOKEN` — другое имя для `OXMCP_BEARER_TOKEN`. Все три остаются в v0.5.0 для совместимости. На остальных страницах используются нынешние написания. Подробности: [Linux](https://github.com/anatolykoptev/oxmcp/blob/main/docs/linux.md), [безопасность](https://github.com/anatolykoptev/oxmcp/blob/main/docs/security.md).

## Модель безопасности

- **Том только для чтения, инструменты с фильтром.** Через монтирование ничего нельзя записать. Но инструмент всё же может менять данные на своём сервере, поэтому сузьте набор вызовов через `--allow-tool`, `--deny-tool` или `--policy-command`. `--read-only-tools` доверяет отметке `readOnlyHint`, которую ставит сервер.
- **Токенам незачем попадать в окружение.** OxMCP отправляет токен только по `https://` или на локальный адрес (loopback). С `--bearer-token-file` или `--bearer-token-command` его нет ни в одной переменной окружения.
- **Локальные монтирования по умолчанию только ваши.** FUSE не устанавливает `allow_other`. Сервер NFS на macOS слушает закрытый сокет Unix в каталоге с правами `0700` и принимает только ваш UID или root, если вы не добавили `--share-user` или `--share-group` ([общий доступ на macOS](https://github.com/anatolykoptev/oxmcp/blob/main/docs/macos.md#mounting)). С virtio-fs любой процесс в гостевой системе, который может запускать инструменты, действует с учётными данными серверной части.
- **Смонтированному серверу вы доверяете.** Сервер `stdio://` работает с правами вашего пользователя, а его описания и результаты попадают в вашу оболочку и к агенту без изменений.

В разделе [Security](https://github.com/anatolykoptev/oxmcp/blob/main/docs/security.md) перечислено, что изолировано, а что нет.

## Планы

[Заметки к выпускам](https://github.com/anatolykoptev/oxmcp/blob/c279ad0c122f29d7d69d3c6f4855fbf926e00780/CHANGELOG.md) описывают то, что уже вышло. Среди нынешних предложений — [обновление папки по `tools/list_changed`](https://github.com/anatolykoptev/oxmcp/issues/30) и [OAuth для удалённых серверов](https://github.com/anatolykoptev/oxmcp/issues/32). За новостями следите в [открытых предложениях по улучшению](https://github.com/anatolykoptev/oxmcp/issues?q=is%3Aissue+is%3Aopen+label%3Aenhancement).

## Документация

- [Linux](https://github.com/anatolykoptev/oxmcp/blob/main/docs/linux.md): FUSE и virtio-fs, расположение и имена файлов, аргументы инструментов, ABI вызова.
- [macOS](https://github.com/anatolykoptev/oxmcp/blob/main/docs/macos.md): устройство NFS, пределы и вызовы инструментов.
- [Windows](https://github.com/anatolykoptev/oxmcp/blob/main/docs/windows.md): монтирование WinFsp, имена, пределы.
- [Безопасность](https://github.com/anatolykoptev/oxmcp/blob/main/docs/security.md): источники токенов, фильтры, правила вызовов, что не изолировано.
- [Предпросмотр импорта](https://github.com/anatolykoptev/oxmcp/blob/main/docs/import.md): что печатает `oxmcp import claude-code` для файла конфигурации Claude Code.
- [Отличия от исходного проекта](https://github.com/anatolykoptev/oxmcp/blob/main/docs/changes-from-upstream.md) и [лицензии](https://github.com/anatolykoptev/oxmcp/blob/main/docs/licenses.md).
- [Как участвовать в разработке](https://github.com/anatolykoptev/oxmcp/blob/main/CONTRIBUTING.md) и [полный указатель](https://github.com/anatolykoptev/oxmcp/blob/main/docs/INDEX.md).

## Происхождение

OxMCP основан на [Xopoko/mcpmount](https://github.com/Xopoko/mcpmount), который начинался как перенос [openai/mcpfs](https://github.com/openai/mcpfs) на Windows, и сохраняет его адаптеры для Linux и ABI вызова. OxMCP переименовывает пакеты (crates) и исполняемые файлы и развивается как независимый проект. Он не связан с OpenAI и не одобрен ею. В [NOTICE](NOTICE) указано происхождение каждой части.

## Лицензия

OxMCP распространяется по [Apache License, Version 2.0](LICENSE). Исполняемый файл для Windows `oxmcp.exe` статически связан с пакетами под GPL-3.0 и распространяется по [GPL-3.0](https://github.com/anatolykoptev/oxmcp/blob/main/LICENSE-GPL-3.0.txt); полный текст — на странице [Licenses](https://github.com/anatolykoptev/oxmcp/blob/main/docs/licenses.md).
