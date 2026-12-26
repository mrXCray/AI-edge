---
kind: translation
source_id: opendlss-press
source_card: _sources/opendlss-press.md
title: "Нейросеть DLSS 5 повторили на Vulkan и запустили на RTX 40 и в браузере"
original_title: "NVIDIA DLSS 5 Gets Open-Source Vulkan Reimplementation, Runs on RTX 40 GPUs and Even in Web Browsers"
date: '2026-09-23'
added: '2026-12-26'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/opendlss-press/opendlss-press.original.md
original_sha256: c6904c7e60060cfc5b2270ff83521bff968341c79c9b19e3721f8439544ffe24
sources:
  - https://wccftech.com/nvidia-dlss-5-gets-open-source-vulkan-reimplementation-runs-on-rtx-40-gpus-and-even-in-web-browsers/
tags: [source, community, media, hardware]
translator: claude
---

# Нейросеть DLSS 5 повторили на Vulkan и запустили на RTX 40 и в браузере

[Оригинал](opendlss-press.original.md) · [Источник](../../../_sources/opendlss-press.md)

> Примечание переводчика: переведён текст целиком.

[Sebastian Castellanos](https://wccftech.com/author/sebastian/) •
23 сентября 2026 года, 14:43 EDT

![Изображение: «DLSS 5 Neural Rendering» от NVIDIA с надписями «Теперь на Vulkan и WebGPU» и «OpenDLSS-NR» и примерами улучшенной архитектурной графики.](https://cdn.wccftech.com/wp-content/uploads/2026/09/Feature-Image-6-728x410.jpg)

[DLSS 5 от NVIDIA](https://wccftech.com/nvidia-dlss-5-launch-biggest-leap-in-rendering-powered-by-neural-technology-lifelike-visuals/) уже привлекла немалое внимание сообщества моддеров, а теперь разработчик *MAAN* выпустил *OpenDLSS-NR* — **открытую и заново написанную на Vulkan реализацию сети Neural Rendering из DLSS 5**. Проект воссоздаёт исходную нейросеть из 71 блока, которая содержится в DLSS-NR (версия среды выполнения и DLL — 310.8.0). Разработчик **заявляет о побитовом совпадении с реализацией NVIDIA, причём не только для итогового изображения, но и для промежуточных выходов**.

> Нейросетевая графика DLSS 5 разобрана методом обратной разработки и заново реализована на Vulkan — от архитектуры до последнего округления.
> тот же вход — тот же выход, что у DLSS5 от Nvidia, 7,8 мс на кадр 1080P на RTX 4070 super
> код и документация: [https://t.co/4IF4S7hv29](https://t.co/4IF4S7hv29)
>
> — MAAN (@maanalaolaqy) [21 сентября 2026 года](https://x.com/maanalaolaqy/status/2102069690067509286?ref_src=twsrc%5Etfw)

В отличие от DLSS Super Resolution, которая восстанавливает изображение высокого разрешения из входного кадра низкого разрешения, DLSS 5 Neural Rendering работает с уже отрисованным кадром: добавляет созданные ИИ детали и корректирует освещение, материалы и черты лица. *OpenDLSS-NR* воспроизводит этот процесс на архитектуре [U-Net](https://en.wikipedia.org/wiki/U-Net), которая сочетает трансформеры со сдвигаемым окном с глобальным [Vision Transformer (ViT)](https://en.wikipedia.org/wiki/Vision_transformer), [активации](https://en.wikipedia.org/wiki/Activation_function) в FP8, [накопление](https://www.hopsworks.ai/dictionary/gradient-accumulation) в FP16 и примерно 141 МиБ [весов модели](https://en.wikipedia.org/wiki/Open_weights).

В реализацию входят также оптимизированные [вычислительные ядра (kernels)](https://modal.com/gpu-glossary/device-software/kernel) на [PTX](https://en.wikipedia.org/wiki/Parallel_Thread_Execution) для тензорных ядер NVIDIA и вычислительные шейдеры на [GLSL](https://en.wikipedia.org/wiki/OpenGL_Shading_Language). *MAAN* приводит предварительные результаты на RTX 4070 SUPER. Время выполнения всей сети такое:

| Разрешение | Время выполнения |
| --- | --- |
| 768 × 768 | 2,8 мс |
| 1920 × 1080 | 7,8 мс |
| 2560 × 1440 | 12,6 мс |
| 3840 × 2160 | 29,3 мс |

Это минимальное время выполнения, зафиксированное за 40 кадров, а не среднее время кадра. И всё же цифры показывают, что реализация работает на архитектуре Ada Lovelace, тогда как NVIDIA официально поддерживает DLSS 5 на GPU серии GeForce RTX 50, а официальную поддержку серии RTX 40 только планирует.

Пожалуй, ещё интереснее то, что в OpenDLSS-NR есть независимая реализация на [WebGPU](https://en.wikipedia.org/wiki/WebGPU). Она воспроизводит ту же нейросеть, не опираясь на тензорные ядра NVIDIA и встроенную поддержку FP8. **Это потенциально открывает путь к запуску технологии на других архитектурах GPU и других платформах, хотя производительность остаётся существенно ниже**. По данным *MAAN*, реализация на WebGPU выполняется за **72 мс** при разрешении 512 × 512, а оптимизированная нативная — примерно за **2,7 мс**.

![](https://raw.githubusercontent.com/maanHimself/OpenDLSS-NR/refs/heads/main/docs/images/cowboy-gramps-nr-on.jpg)

*Сравнение: DLSS 5 NR ВЫКЛ. и ВКЛ. Источник: [страница OpenDLSS-NR на GitHub](https://github.com/maanHimself/OpenDLSS-NR/blob/main/docs/images/cowboy-gramps-nr-on.jpg)*

Есть, однако, и важные ограничения. **Репозиторий не распространяет закрытые веса модели NVIDIA: пользователи должны предоставить их сами**. Кроме того, ***OpenDLSS-NR* сейчас — самостоятельная реализация, а не готовый к установке мод для существующих игр**. В неё входит демонстрационный рендерер на движке *[Filament](https://github.com/google/filament)* от Google с векторами движения и временной обратной связью, но DLSS Super Resolution она не реализует.

И всё же для сообщества моддеров это интересная разработка, тем более что энтузиасты продолжают пробовать перенести новейшие технологии нейросетевой графики NVIDIA на более старые GPU RTX и другое оборудование.

*OpenDLSS-NR* доступна на [*GitHub*](https://github.com/maanHimself/OpenDLSS-NR) по лицензии MIT, а дополнительные сведения и демонстрации — в [исходном посте *MAAN* в X](https://x.com/maanalaolaqy/status/2102069690067509286).
