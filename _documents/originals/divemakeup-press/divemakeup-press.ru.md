---
kind: translation
source_id: divemakeup-press
source_card: _sources/divemakeup-press.md
title: "Замена Skydive размером 30 МБ работает на Mac и Windows"
original_title: "New open-source OpenAI Skydive alternative is just 30 MB, runs natively on Mac and Windows"
date: '2026-12-18'
added: '2026-12-26'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/divemakeup-press/divemakeup-press.original.md
original_sha256: 8a71d9de9ca5acbfc292935ac29e8fc75b44ab30f14ddd045b42ae02433116b0
sources:
  - https://www.notebookcheck.net/New-open-source-OpenAI-Skydive-alternative-is-just-30-MB-runs-natively-on-Mac-and-Windows.1482396.0.html
tags: [source, community, agents, adoption]
translator: claude
---

# Замена Skydive размером 30 МБ работает на Mac и Windows

[Оригинал](divemakeup-press.original.md) · [Источник](../../../_sources/divemakeup-press.md)

> Примечание переводчика: переведён текст целиком.

![По умолчанию Dive Makeup работает как наглядный наставник и только смотрит на экран.](../../../_media/divemakeup-press/tutor.png)

ⓘ GitHub, обработано редакцией

По умолчанию Dive Makeup работает как наглядный наставник и только смотрит на экран.

Dive Makeup — новая альтернатива Skydive с открытым исходным кодом, целиком написанная на Go. Приложение размером около 30 МБ нативно работает в macOS и Windows. Сначала это экранный наставник, который ничего не меняет, а мышью и клавиатурой он управляет только после вашего явного согласия.

[Anubhav Sharma](https://www.notebookcheck.net/Anubhav-Sharma_367.212978.0.html), опубликовано 18 декабря 2026 года

[ИИ](https://www.notebookcheck.net/Topics.92152.0.html?tag=219) [Открытый исходный код](https://www.notebookcheck.net/Topics.92152.0.html?tag=255) [Программы](https://www.notebookcheck.net/Topics.92152.0.html?tag=77)

[Skydive от OpenAI](https://www.notebookcheck.net/Skynet-Not-yet-OpenAI-s-Skydive-lets-ChatGPT-take-control-of-your-Mac.1479677.0.html) вышел меньше недели назад. С тех пор соперники с открытым кодом появляются на GitHub почти каждый день. Мы уже писали о [Freefall](https://www.notebookcheck.net/OpenAI-s-Skydive-gets-an-open-source-rival-built-in-just-30-minutes.1481751.0.html), который, как сообщалось, собрали примерно за 30 минут. Теперь наше внимание привлёк ещё один — Dive Makeup. Его главный козырь — размер: всё приложение весит около 30 МБ.

Разработчик web-casa написал Dive Makeup целиком на Go. Оболочки Electron или WebView здесь тоже нет: интерфейс рисуется нативно на GPU. Во многом поэтому приложение такое маленькое. К тому же оно нативно работает в macOS 14 и новее, а также в Windows 10 и 11. Поддержка Linux пока в предварительной версии. Skydive же вышел только для Mac, внутри приложения [ChatGPT](https://www.notebookcheck.net/ChatGPT-dots-can-email-people-for-you-When-they-skip-the-draft.1480499.0.html).

![](../../../_media/divemakeup-press/desktop.png)

ⓘ GitHub

Отдавать компьютер сразу не придётся. По умолчанию Dive Makeup работает как наглядный наставник и только смотрит: следит за экраном и рисует поверх него живые пометки, сквозь которые можно щёлкать. Управление мышью и клавиатурой включается, только если вы сами это разрешите. И даже тогда действия, которые что-то меняют, требуют вашего одобрения. Кроме того, захват экрана приостанавливается, когда на переднем плане менеджер паролей, экран блокировки или системный запрос на вход. Двойное нажатие Esc или просто движение мышью мгновенно отзывает управление.

Ключ API нужен свой. Среди поддерживаемых вариантов — [Qwen Omni Realtime](https://www.alibabacloud.com/help/en/model-studio/realtime) для голоса, [Gemini](https://www.notebookcheck.net/Gemini-s-Nano-Banana-3-edits-photos-object-by-object-even-for-free.1472705.0.html), а также планировщики, совместимые с OpenAI или Anthropic. Вдобавок встроенный сервер MCP позволяет Claude Desktop, Cursor и Codex использовать приложение как инструмент. Есть даже учебные рабочие пространства, которые работают без сети и вообще не требуют ключа API.

Проект ещё совсем молодой: на GitHub у него меньше 100 звёзд и пока всего восемь коммитов. Skydive тем временем доступен только в тарифе ChatGPT Pro за $100, где пользоваться им можно не больше пяти часов в неделю.

Dive Makeup бесплатен и распространяется по лицензии Apache-2.0. Скачать его можно на странице проекта на GitHub, [здесь](https://github.com/web-casa/divemakeup).

## Источники

[yeagoo на GitHub](https://github.com/web-casa/divemakeup)
