# Большая подборка: инструменты, подходы и дизайн-референсы
<!-- framewright-accounting: {"kind":"research","tool_ids":["r2m","codebase-memory-mcp","lumine2","h3-ncnn-vulkan","veed-fabric-h3","nuance-emma","karles22","hunyuan3d-cloud","lemo-opuscar","janestreet-socratic-tutor","kvyverse-octahedral-impostors","unlimited-svg","gemini-live","reshoot-4d","modulify","landddding","motionin-design","iconly-design","font-in-logo","recent-design","60fps-design","footer-design","backgrounds-supply","posts-design","beui","wonderlist-design","mobbin","logo-to-use","paperanimation","simulon","hunyuan3d-2"]} -->

Подборка от 2 декабря 2026; разбор и интеграция завершены 3 декабря. **47 ссылок → 30 основных позиций и один отдельный визуальный референс. 28 новых review-карточек, обновления Emma и Unlimited-SVG, отдельное уточнение прежней Hunyuan3D-2.** Подсчёт относится к записям обзора, а не к проверенным в работе инструментам.

Прочитаны первоисточники, исходные README/лицензии и публичные метаданные. Авторские demos, benchmark-цифры и описание экспорта не считаются нашими испытаниями. Не запускались установки, model inference, платные запросы, загрузки своих медиа или новые подключения. Исследовательские/noncommercial варианты сохраняются: их не исключаем лишь из-за невозможности коммерческого применения. Применимые ограничения конкретного источника и ресурсы оцениваются отдельно.

## Что пробовать первым — предложение, не запуск

| Направление | Ограниченная будущая проба | Куда относится |
| --- | --- | --- |
| Lemo-Opuscar | Один свой 8с beat: CRT/circuit или evidence-style против текущей графики; движение, читаемость, точечная правка | STYLE-ROTATION-01; сохранить принятую айдентику ZERO |
| Unlimited-SVG MLX | Свои UI/документ/рисунок → SVG; точный текст/слои, затем анимация одного слоя | Уже существующий SVG-кандидат; runtime/storage отдельно |
| Kvyverse method | Своя модель/atlas, 8с одинаковой камеры; silhouette/parallax/seams | PREVIS-01; исходный editor-код без найденной лицензии не копировать |
| Paper Animation | 8с своего несекретного документа против native paper baseline; cold palette, текст, watermark | Новое сравнение инструмента; принятый Paper Crumple VAT не переоткрывать |
| Fabric H3 / Simulon | Диалоговый портрет или небольшой AR-prop shot — после выбора доступа/кредитов | AVATAR6-LIPSYNC-01 / PREVIS-01; это условные резервные пробы |

Внешние генерации не выбираются ради счётчика. Первичная подготовка лёгкой пробы — до 20 минут; если нужны новая тяжёлая среда, платный доступ или неподтверждённое разрешение, оставить условный резерв. Все family/lifecycle rows и текущие паузы сохраняются. Чтение этой подборки не возобновляет ZERO, PLAUD, клип или учебный курс.

## Кодовая графика и материалы для фильма

### [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)

**Роль:** Кодовые визуальные стили и методы. 99 авторских демонстраций/стилей с prompts и кодом без video-model. Особенно CRT ASCII, circuit-board, чертёжные и evidence styles. Автор ориентирует на Claude; воспроизводимость через Codex и наш стек не проверена.

**Условия и среда:** Code MIT; demo-media CC BY4.0 с отдельными исключениями. Docs CC BY-NC4.0 имеют дополнительный grant для создания своих, включая коммерческие/клиентские фильмы; перепродажа/встраивание библиотеки в сервис не покрываются автоматически. Чужие assets/voice tracks отдельно. Выборочная адаптация под уже установленный renderer; разные стили могут требовать Blender/браузер/шрифты. Не устанавливать весь toolkit или skill автоматически.

**Следующая возможная проверка:** STYLE-ROTATION-01:один свой8с сюжетный beat в двух подходящих code-styles против текущей графики. Сохранить принятую айдентику ZERO, cold palette, lime statuses; проверить движение, читаемость и точечную правку текста.

### [Baidu Unlimited-SVG · MLX / ZeroGPU follow-up](https://huggingface.co/dennny123/Unlimited-SVG-mlx-8bit)

**Роль:** Редактируемая графика из растров. Новый community MLX8bit route для Apple Silicon и hosted ZeroGPU дополняют прежнюю карточку. Автор MLX заявляет3.7GB weights/~5GB peak и~125tok/s на16GBM4; это не наши измерения. Нужна chunked SAM-attention правка, прямой stock mlx-vlm вызов может OOM. ZeroGPU metadata показывает RUNNING, не доказанный свободный GPU/успешный job.

**Условия и среда:** Code/model MIT заявлены; сторонняя конверсия и input artwork проверяются отдельно. Не выполнять remote code и не открывать generated SVG scripts/external refs без проверки. AppleSilicon MLX, community infer_mlx.py + SAM patch; отдельная среда/веса. Hosted вариант — upload/квота и доступ; ничего не запускалось.

**Следующая возможная проверка:** Один свой cold UI, документ и рисунок → SVG; exact text/позиции/группы против исходника. Затем5–10с анимации одного слоя и одна правка. Это расширение существующего SVG-кандидата, не новая модель в счётчике.

### [Kvyverse · octahedral tree impostors](https://x.com/vladkrutenyuk/status/2127454082696991104)

**Роль:** Объёмные дальние планы при меньшей геометрии. По двум читаемым постам автора:64-view atlas, blending трёх видов,8silhouette strips и depth parallax для уменьшения ghosting. Это 2.5D оптимизация деревьев, не новые действия/персонажи и не полноценная геометрия для любых ракурсов. Страницы demo/editor — JS shells; интерактивная сцена не проверялась.

**Условия и среда:** Открытость исходника в browser-editor не равна найденной OSS-лицензии. Право копировать конкретный код/дерево не установлено; метод можно отдельно реализовать на своих assets. Three.js/WebGL/WebGPU route требует конкретной проверки; существующий локальный Three-стек подходит только как baseline.

**Следующая возможная проверка:** PREVIS-01:своя модель дерева,8с одинаковой lateral camera с near/far passes; mesh vs собственный impostor. Проверить silhouettes/parallax/seams, кадрирование и контролируемую нагрузку.

### [Paper Animation](https://paperanimation.ai)

**Роль:** Бумажные insert/transitions и newspaper graphics. Browser animation по своему изображению/keyword; есть paper/newspaper/magazine styles. Public copy противоречива по clean export: конкретный plan говорит Free с watermark. Custom paper textures,transparent PNG и batch отмечены roadmap, не текущие гарантированные функции.

**Условия и среда:** Free watermarked; clean/private exports рекламируются $9/mo или $39 lifetime. Уточнить текущие terms/community visibility перед upload. Платёж не выбран; raw/template assets не считать OSS. Browser Mac/Windows/mobile, advertised no local GPU. Экспорт/кодек/alpha/цвет не проверены.

**Следующая возможная проверка:** 8с собственного несекретного соглашения против принятого Paper Crumple VAT baseline:точный текст,cold palette,тайминг,watermark и реальный format. Не обещать current alpha/custom textures.

## Персонажи, голос и телефонная постановка

### [VEED Fabric H3](https://api.veed.io/models/fabric-h3)

**Роль:** Оживление портретов / диалог / исполнение. Изображение+готовое speech-аудио+prompt → говорящий персонаж с управляемыми жестами/камерой. API принимает0.25–14с, отдаёт24fps; native768p, 1080p/2k — upscale. Демонстрации исполнения не доказывают стабильность нашего персонажа.

**Условия и среда:** Проприетарный платный API, отдельный ключ/баланс. Опубликовано $0.125–0.25/с:10с примерно$1.25–2.50 до иных условий; это оценка, не расход. Права на портрет/голос и условия сервиса отдельно. Облачный HTTP API, публично доступные input URL; local Mac только клиент. Account/credit access не проверялся.

**Следующая возможная проверка:** AVATAR6-LIPSYNC-01:8с своего вымышленного лица с существующей английской репликой; один жест и static camera. Сверить lip sync, лицо, руки, сохранённый звук и эффективное разрешение.

### [Nuance Labs · Emma / Nuplex API](https://emma.nuancelabs.ai/)

**Роль:** Живой диалог / репетиция сцен. Новый JS SDK описывает WebRTC full-duplex с камерой/микрофоном, backend session tokens и tool events. Personas-документация перечисляет фиксированные sam/sonia/mira; prompt меняет роль, не лицо/голос. Emma-demo не равна произвольному аватару или офлайн lip-sync экспорту.

**Условия и среда:** Проприетарный сервис, кредиты по времени разговора и лимиты плана. Цена/экспорт/права на запись конкретного аккаунта не установлены; камера SDK включена по умолчанию. Browser HTTPS/localhost, WebRTC/LiveKit; API key на сервере. Публичная platform-страница не прочиталась, сессия не запускалась.

**Следующая возможная проверка:** После доступа:20с синтетического диалога, camera off; одна перебивка и пауза. Проверить barge-in, длительность/остаток кредита, clean shutdown и допустимость записи. Для ZERO — репетиция диалога, не замена канонического лица.

### [Simulon / Spaces](https://x.com/diveshnaidoo/status/2127823318170341383)

**Роль:** AR/3D staging в реальной съёмке. Официальные stores описывают создание/повторное использование subjects, AR placement, AI relighting и prompt video. Пост разработчика показывает clone из2фото на iPhone — авторская демонстрация, не наш тест identity/export. Не доказан полный3D scene export.

**Условия и среда:** Проприетарное приложение с in-app purchases; starter/free usage, custom assets требуют paid plan по store. Права likeness/voice, output и credits конкретного аккаунта не установлены. iOS/iPadOS и Android listings читаемы (Apple через web-reader); совместимость конкретного устройства/Spaces rollout/разрешения отдельно. Не считать MacApp по наличию AppStore-навигации.

**Следующая возможная проверка:** После owner-selected device/access:свой нейтральный prop в5–10с phone shot; orbit/occlusion/shadow/масштаб, затем повтор subject в другом плане. Лицо/PLAUD только отдельным выбранным входом, не запускать paused проекты.

### [Gemini 4 Live / Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/)

**Роль:** Живое аудио, перевод и визуальные подсказки. Официальное объявление2Dec:streaming conversation/translation, proactive video preview и большая библиотека голосов. Это Live API, а не автоматически готовый dubbing/сведение фильма. Заявления о latency/quality принадлежат Google.

**Условия и среда:** Проприетарный API/план, квоты и права на output отдельно. Voice replication ограничена Tier3 и consent verification; для проб достаточно preset, клонирование не требуется. Gemini/Translate apps или AI Studio/Live API с rollout/account support. Наличие доступа в нашем аккаунте не проверялось.

**Следующая возможная проверка:** После отдельного admission:20с собственной EN-реплики →RU/FR streaming; числа/имена/negations, drift голоса, задержка и эхо. Не переносить Live-результат на точный SRT/time-aligned dubbing.

## 3D и тяжёлые генеративные/игровые маршруты

### [Reshoot 4D](https://github.com/itsmetamike/reshoot-4d)

**Роль:** Новый виртуальный ракурс снятого действия. ComfyUI capture →4D/mannequin or4DGS →camera path →ReDirector →LTX2.3 final synthesis. Обещает изменить ракурс видео, а не просто zoom still. Скрытые части тела/фона достраиваются; идентичность и контакт требуют проверки.

**Условия и среда:** Code AGPL3; GVHMR/SMPL-X и Turbo view LoRA имеют research/noncommercial ограничения, LTX/Gemma/dependencies отдельные. Некоммерческий тест остаётся допустимым направлением при выполнении конкретных terms; коммерческий маршрут отдельный. Авторский reference Ubuntu24.04/RTX3090 24GB/64GBRAM; плановый disk allowance≥200GiB. Capture+среды тяжёлые; родной Mac-проход не доказан, не ставить сейчас.

**Следующая возможная проверка:** Дальнейшая PREVIS/RECON-ветка:свой4с phone-shot, небольшой боковой сдвиг камеры, compare source/draft/final. Проверить лицо/руки/occlusion/ground contact и неизменность действия; затем import своей Blender camera.

### [Lumine 2](https://www.lumine2-ai.org/)

**Роль:** Игровой агент / будущие machinima-пробы. Агент Qwen3.5-9B смотрит игровой экран и управляет клавиатурой/мышью. Публичные прохождения и память SASH — результаты авторов; это не генератор игровых миров и не гарантированный постановщик сцены.

**Условия и среда:** Код и модель заявляют Apache-2.0; dataset — CC BY 4.0, но права на сами игры/персонажей/записи отдельны. Сервер Linux/WSL2 x86_64, Python3.13, CUDA13; адаптированы RTX5090/H100. Windows-клиент. Mac/Metal не подтверждены.

**Следующая возможная проверка:** Позже на подходящем узле: свой/разрешённый офлайн уровень, 30с навигации и повтор команды с отключением ввода; проверить тайм-аут/escape, действия и воспроизводимость. Не подключать личные игровые аккаунты автоматически.

### [MiniMax-H3 ncnn Vulkan](https://github.com/nihui/h3-ncnn-vulkan)

**Роль:** Локальное video+audio generation. Порт MiniMax-H3: текст, ключевые кадры и мультимодальные референсы → видео со стереозвуком. Есть macOS universal/Vulkan, streaming весов. Это другой продукт, чем VEED Fabric H3. Поддержка binary ≠ проверенная скорость на Mac.

**Условия и среда:** Runtime Apache-2.0, преобразованные веса сохраняют MiniMax H3 Community License: исключены EU/UK/ROK/USA, включая hosted use. Нужен применимый отдельный grant; некоммерческая цель это условие не снимает. Основной T2VA-набор около128GB, полный около206GB, плюс десяткиGiB paging. Текущий лёгкий маршрут не выбран; CUDA не нужна, но Vulkan/RAM/диск обязательны.

**Следующая возможная проверка:** Только после разрешения и storage/compute admission: собственные первый/последний кадры, 2–3с; контакт/идентичность/звук/время/пик памяти. Никакой загрузки весов в этом разборе.

### [Tencent Hy3D 3.6 · hosted API](https://www.tencentcloud.com/document/product/1300/86390)

**Роль:** Предметы и реквизит из изображения. Данная ссылка ведёт к Hy3D3.6 TokenHub API, а не к OSS Hunyuan3D-2. Асинхронная image-to-3D задача, по умолчанию OBJ/GLB; дополнительные STL/USDZ/FBX зависят от параметров. Browser-shell3d.hunyuan не доказывает доступность экспорта аккаунту.

**Условия и среда:** Облачные TokenHub terms/биллинг/права на output проверяются отдельно. Нельзя автоматически перенести ни Apache/MIT, ни запреты Community2.0 на этот hosted контракт без чтения выбранных условий. Cloud account/API key/permission, job quota. Local Mac — клиент; текущая авторизация, бесплатные квоты и стоимость неизвестны.

**Следующая возможная проверка:** После проверки применимых условий: один свой простой prop → GLB, открыть в Blender; единицы/UV/оборотная сторона/holes/materials/file size. Не считать предмет готовой сценой.

### [R2M · Blender → 3ds Max](https://getr2m.com/blender-to-3ds-max)

**Роль:** Перенос сцен партнёру/рендеру. Прямой импорт .blend в 3ds Max, re-sync/live link, коллекции, экземпляры, материалы и камеры. Автор проверял Blender 3.6/5.2 и Max 2021–2027; сохранение кадрирования, модификаторов и материалов требует собственного сравнения.

**Условия и среда:** Проприетарный плагин; заявлена 14-дневная проба. Обычная perpetual-цена €99 без VAT; текущая акция не основание для покупки. Лицензия Max отдельная. Windows с лицензированным 3ds Max; текущий native Mac не исполняет принимающую сторону.

**Следующая возможная проверка:** Когда нужен Max: один свой .blend с instances/Geometry Nodes/камерой → импорт, затем одна правка и re-sync; сверить трансформы, связи, кадр и сохранённые Max-правки.

### [Immortal Arts · karles22](https://tools.immortal-arts.com/)

**Роль:** Рендер существующего USD/Houdini stage. Cyсles как native Hydra2 render delegate для Houdini22 Solaris: USD/MaterialX, viewport/husk. Не библиотека всех VFX и не генератор сцен; соответствие Karma приближённое.

**Условия и среда:** Проприетарный продукт с demo; Indie/Studio и Houdini-лицензия отдельно. Demo/водяной знак и подходящая edition проверяются до использования. Windows10/11 x64, Houdini22.0.466; NVIDIA RTX20–50 или x86 CPU; RAM16GB min/32GB recommended. Нет Linux/macOS/ARM, AMD/Intel GPU не поддержаны.

**Следующая возможная проверка:** При появлении нужного Windows/Houdini хоста: один свой USD с прозрачностью/дисплейсментом →8с Karma/Cycles; проверить материалы/тени/движение/время и повторное открытие.

## Внутренние методы и обучение

### [Codebase Memory MCP](https://github.com/DeusData/codebase-memory-mcp)

**Роль:** Внутренняя инженерная работа. Локальный постоянный граф кода, документов и инфраструктуры, поиск связей/влияния изменений через CLI/MCP. Это структурная память репозитория, а не память сюжета и не поисковик видеосцен. CBM Lens — отдельный beta-компаньон.

**Условия и среда:** MIT. Индексация не требует облачного ключа; установщик может менять конфиги клиентов/хуки, а browser-AI опционально скачивает модель. Ничего не подключено. Документированы native локальные маршруты; наличие бинарника и совместимость нашей среды не проверялись.

**Следующая возможная проверка:** На отдельной копии маленького публичного рецепта: пять заранее известных зависимостей против rg/нынешнего чтения; точность, ложные связи, размер индекса, повторное открытие; без auto-connect.

### [Jane Street · Socratic Tutor](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md)

**Роль:** Метод обучения / контроль усвоения. SKILL с диагностикой, картой навыков, вопросами по одному, повторением и финальной проверкой. Полезен для методики уроков/интервью; не генератор видео и не следует запускать на обычном вопросе пользователя.

**Условия и среда:** MIT репозитория. Прочитано как исследуемый документ; сторонние инструкции не установлены и не активированы. Метод для текущего агента; отдельный runtime не нужен. Результат требует реального диалога с обучаемым, не чтения файла.

**Следующая возможная проверка:** Только выбранный учебный разбор:одна своя тема, короткий входной/выходной transfer-вопрос. Проверить, выявляет ли пробелы без нежелательного допроса; course holds сохраняются.

## Web, компоненты и дизайн-референсы

### [Modulify + templates](https://modulify.ai)

**Роль:** Сайты/прототипы/макеты для screencast. Prompt/screenshot/template →редактируемый website/web app; CMS/hosting заявлены. Templates — та же платформа, не второй инструмент. Свободное клонирование template не доказывает свободный source export/развёртывание без подписки.

**Условия и среда:** Проприетарный SaaS; выбранный template/assets, лимиты генерации/host/export и commercial terms не подтверждены. Browser/account; без создания проекта и платных вызовов.

**Следующая возможная проверка:** DESIGN-SKILLS-01:после выбора платформы одна непубликуемая страница в трёх viewport; проверить экспорт/адаптивность/сохранение и ровно одну chat-правку.

### [landddding.com · unverified](https://landddding.com)

**Роль:** Предложенный источник landing references. Переданный домен не разрешился при двух прямых проверках с www/без; web reader тоже не открыл. Содержание и актуальность не подтверждены. Не подменён похожим по написанию сайтом.

**Условия и среда:** Не установлены, поскольку источник недоступен. Не использовать материалы по предположению. ACCESS_FAILED:DNS для указанного домена; это не вывод обо всех похожих ресурсах.

**Следующая возможная проверка:** Повторить только после рабочего URL/изменения доступности; затем проверить оригинальные сайты и условия.

### [motionin.design](https://motionin.design)

**Роль:** Интерактивные секции / motion references. Текущий сайт — gallery premium/free interactive sections и готовых prompts, а не доказанный full-site prompt generator. Есть специфичные camera/scroll/physics-like descriptions; их выполнимость отдельная.

**Условия и среда:** Free/Paid sections; доступность copy-prompt не даёт blanket licence на изображения/код/шрифты. Условия выбранной секции перед переносом. Browser/code-reference; зависимости выбранного примера (GSAP/Three/etc.) проверяются отдельно.

**Следующая возможная проверка:** DESIGN-SKILLS-01:одна своя section по методу, responsive/reduced-motion, seekable capture8с; без скопированных чужих фото и без замены общего сайта.

### [Iconly · app icon reference library](https://iconly.design)

**Роль:** Референсы иконок. Страница показывает иконки реальных apps/games/web; полезна для формы/контраста/плотности. Это не подтверждённый универсальный свободный icon pack.

**Условия и среда:** Иконки/бренды сохраняют свои права. Перерисовка собственного символа предпочтительна копированию логотипа. Browser reference, runtime не нужен.

**Следующая возможная проверка:** Перед использованием:сделать свой статусный знак в серии, проверить16/32px и контраст; не считать чужую иконку готовым asset.

### [Font In Logo](https://fontinlogo.com)

**Роль:** Подбор типографического направления. Поиск шрифтов известных логотипов, есть verified matches. Название гарнитуры не даёт право скачать/встроить её и не делает логотип подходящим для ZERO.

**Условия и среда:** Лицензия каждой гарнитуры, embedding/server/video usage и trademark отдельно. Для текущей серии сохраняется принятый title style; ASCII касается внутренних сообщений. Browser reference; шрифты не скачивались.

**Следующая возможная проверка:** Свой заголовок двумя уже разрешёнными гарнитурами, preview320px/кириллица и10с статуса; выбирать структуру, не копировать бренд.

### [Recent Design](https://recent.design)

**Роль:** Визуальная reference-подборка. Коллекция web/interface/branding/motion/illustration/posters и launch videos. Наличие на главной не доказывает награду/эффективность каждого примера.

**Условия и среда:** Референсы чужих работ, не asset licence; условия и оригинал конкретной работы отдельно. Browser reference.

**Следующая возможная проверка:** Одна доска из трёх примеров под конкретный brief, затем собственный5–10с motion beat с зафиксированной причинной идеей.

### [60fps.design](https://60fps.design)

**Роль:** Микроанимации и монтаж UI. Примеры анимаций реальных iOS интерфейсов; полезны для easing, transitions и interaction timing. Это inspiration/video library, не reusable source-code renderer.

**Условия и среда:** Free/Pro access и права на экранную запись/бренды отдельно; просмотр не разрешает включать запись в фильм без основания. Browser reference; никакого подключения/скрейпинга аккаунта.

**Следующая возможная проверка:** По одной interaction измерить anticipation/action/settle, реализовать собственную8с сцену, проверить deterministic seek и reduced-motion.

### [Footer.design](https://footer.design)

**Роль:** Композиция низов страниц / end cards. Курируемые footers по типографике, grid, animation и другим признакам. Полезно для ритма/иерархии; не готовые лицензированные end-card assets.

**Условия и среда:** Чужие дизайны/логотипы отдельно; site browsing не переносит право копирования. Browser reference.

**Следующая возможная проверка:** Один свой экран финальных credits:контраст, иерархия, mobile crop и достаточное время чтения. Не менять текущий delivery template ради галереи.

### [Backgrounds Supply](https://backgrounds.supply)

**Роль:** Фоны и градиенты. Коллекции full-resolution backgrounds, browser Gradient Lab и опциональная генерация. Для фактического обзора фон не должен выглядеть как документальный кадр.

**Условия и среда:** Full-resolution/commercial licence связаны с доступом; Gradient Lab заявлен free. AI generation использует отдельные кредиты. Проверить выбранный output licence. Browser/asset route; новая генерация не запускалась.

**Следующая возможная проверка:** Свой neutral/cold gradient как baseline и один разрешённый фон;8с с текстом, проверить compression banding/контраст/движение и crop.

### [posts.design](https://posts.design)

**Роль:** Социальная графика / covers / OG. Библиотека реальных posts,headers,OG брендов с поиском. Референс сетки и информационной иерархии, не набор разрешённых изображений для монтажа.

**Условия и среда:** Доступ Free/paid и права на чужие картинки/бренды раздельны. Оригинальные assets не переносить автоматически. Browser reference.

**Следующая возможная проверка:** Под один свой обзор сделать cover+OG с общими tokens; проверить обещание заголовка,320px и читаемость без копирования чужого бренда.

### [beUI](https://beui.dev)

**Роль:** Редактируемые UI-анимации и лёгкие интеракции. React/Next/React Native компоненты, motion/tokens, registry/MCP/skill и sounds. Может помочь экранной графике или демо-интерфейсу; не готовый видеоредактор.

**Условия и среда:** Публичная библиотека MIT с сохранением notices; Pro имеет отдельную paid licence. Звуки/изображения выбранного компонента проверяются, не считать весь сайт одной MIT-выдачей. Existing browser React route possible; установка dependency/skill/MCP отдельно и не выполнялась.

**Следующая возможная проверка:** DESIGN-SKILLS-01:один свой8с компонент с press/settle и reset; проверить out-of-order seek, export24fps, mobile. SFX сравнить с mute, не добавлять по умолчанию.

### [Wonderlist](https://wonderlist.design)

**Роль:** Figma website layouts. Платная подборка127 website designs по категориям; обещает Figma-макеты. Это исходные layouts, не production website и не автоматическая адаптивная верстка.

**Условия и среда:** Paid product; licence выбранного пакета, client reuse/redistribution и fonts/images требуется прочитать до использования. Рекламный timer не подтверждает выгодность. Browser/Figma access, покупка не выбрана.

**Следующая возможная проверка:** DESIGN-SKILLS-01 при существующем доступе:один layout на свои assets →mobile/desktop; проверить editability,export и responsive assumptions.

### [Mobbin](https://mobbin.com)

**Роль:** Экраны, flows и реальные UX-паттерны. Референсы shipped screens/flows, есть MCP-направление и Free/account/paid access. Это сравнение реальных паттернов, а не licence на интерфейсы/изображения и не готовый генератор.

**Условия и среда:** Доступ и права на конкретные screenshots отдельны; новый MCP/подписка не подключались. Утверждение эффективности UI требует данных, не позиции в галерее. Browser; existing Lazyweb-first UI policy сохраняется, новую параллельную систему не создавать.

**Следующая возможная проверка:** По конкретной UI-задаче сравнить3 relevant flows с текущим reference route; сверить покрытие и пригодность, не оценивать результат по количеству картинок.

### [Logo To Use](https://logotouse.com)

**Роль:** Placeholder-логотипы для макетов. Ресурс собственных/premium placeholder marks, не просто свободные логотипы известных компаний. Полезен для demo UI, но не как новая айдентика серии.

**Условия и среда:** Коммерческая licence заявлена на Pro; free browsing не равен commercial download. Проверить выбранный знак и ограничения перепродажи/регистрации. Browser/asset route; ничего не скачано для фильма.

**Следующая возможная проверка:** Перед включением в макет проверить licence и читаемость16–64px; заменить на свой нейтральный знак, если разрешение неизвестно.

## Визуальный референс и неподтверждённые места

[Reddit — Glitched](https://www.reddit.com/r/oddlyterrifying/comments/1y7d5x0/glitched/): заголовок/автор поста доступны через web-reader; само движущееся видео покадрово не разбиралось. Не установлен использованный генератор, making-of или разрешение на повторное использование. Сохранено как референс для будущей собственной uncanny/glitch-пробы; инструментом не посчитано.

`landddding.com` и `www.landddding.com`: DNS ACCESS_FAILED; похожий домен не подставлялся. Kvyverse article/editor при прямом чтении возвращают JS shell: метод описан по читаемым постам автора, фактическое исполнение shader/editor не подтверждено. Lumine shell дополнен связанным официальным repo/model card. Apple Simulon прочитан через web-reader после ошибки прямого fetch. Nuance platform не открылась, но публичные SDK/personas/credit docs прочитаны; доступ аккаунта неизвестен.

## Важные различия для будущего продакшна

- MiniMax-H3 ncnn и VEED Fabric H3 — разные продукты. Apache-лицензия runtime не заменяет Community License весов.
- Hosted Hy3D3.6 — отдельный маршрут от прежнего Hunyuan3D-2; условия нельзя переносить между ними автоматически.
- MLX и ZeroGPU — новые способы запуска прежнего Unlimited-SVG, а не два новых генератора в счётчике.
- Motionin — секции/prompts; Recent — reference library, а не подтверждённая award-list. Iconly сейчас показывает реальные app icons, не доказанный свободный pack.
- Доступ к Mobbin/60fps/posts/логотипам и шрифтам не заменяет разрешение использовать конкретные assets. При actual UI-задаче сохраняется текущий Lazyweb-first маршрут.
- Собственные фильмы по Lemo допускаются дополнительным grant, включая коммерческие; это не автоматическое разрешение публиковать всю Markdown-библиотеку в своём продукте.
- Paper Animation: специфичная страница плана важнее общей фразы о clean export; Free указан с watermark. Custom paper/alpha PNG находятся в roadmap.

## Все исходные ссылки и дедупликация

| № | Ссылка | Каноническая позиция |
| --- | --- | --- |
| 1 | [источник](https://getr2m.com/blender-to-3ds-max) | R2M · Blender → 3ds Max |
| 2 | [источник](https://github.com/DeusData/codebase-memory-mcp) | Codebase Memory MCP |
| 3 | [источник](https://www.lumine2-ai.org/) | Lumine 2 |
| 4 | [источник](https://github.com/nihui/h3-ncnn-vulkan) | MiniMax-H3 ncnn Vulkan |
| 5 | [источник](https://huggingface.co/nihui-szyl/h3-ncnn/tree/main/h3) | MiniMax-H3 ncnn Vulkan |
| 6 | [источник](https://api.veed.io/models/fabric-h3) | VEED Fabric H3 |
| 7 | [источник](https://www.reddit.com/r/oddlyterrifying/comments/1y7d5x0/glitched/) | Reddit visual reference |
| 8 | [источник](https://emma.nuancelabs.ai/) | Nuance Labs · Emma / Nuplex API |
| 9 | [источник](https://www.nuancelabs.ai/research/meet-emma-the-first-nuplex-persona) | Nuance Labs · Emma / Nuplex API |
| 10 | [источник](https://platform.nuancelabs.ai/) | Nuance Labs · Emma / Nuplex API |
| 11 | [источник](https://docs.nuancelabs.ai/js-sdk) | Nuance Labs · Emma / Nuplex API |
| 12 | [источник](https://tools.immortal-arts.com/) | Immortal Arts · karles22 |
| 13 | [источник](https://www.tencentcloud.com/document/product/1300/86390) | Tencent Hy3D 3.6 · hosted API |
| 14 | [источник](https://3d.hunyuan.tencent.com/) | Tencent Hy3D 3.6 · hosted API |
| 15 | [источник](https://github.com/lemomo-ai/lemo-opuscar) | Lemo-Opuscar |
| 16 | [источник](https://lemomo-ai.github.io/lemo-opuscar/) | Lemo-Opuscar |
| 17 | [источник](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md) | Jane Street · Socratic Tutor |
| 18 | [источник](https://x.com/vladkrutenyuk/status/2127454082696991104) | Kvyverse · octahedral tree impostors |
| 19 | [источник](https://x.com/vladkrutenyuk/status/2126703284819751200) | Kvyverse · octahedral tree impostors |
| 20 | [источник](https://kvyverse.com/octahedral-tree-impostors) | Kvyverse · octahedral tree impostors |
| 21 | [источник](https://kvyverse.com/editor/world/6b0041d2e78fe5de949e5722) | Kvyverse · octahedral tree impostors |
| 22 | [источник](https://huggingface.co/dennny123/Unlimited-SVG-mlx-8bit) | Baidu Unlimited-SVG · MLX / ZeroGPU follow-up |
| 23 | [источник](https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU) | Baidu Unlimited-SVG · MLX / ZeroGPU follow-up |
| 24 | [источник](https://huggingface.co/baidu/Unlimited-SVG) | Baidu Unlimited-SVG · MLX / ZeroGPU follow-up |
| 25 | [источник](https://github.com/baidu/Unlimited-SVG) | Baidu Unlimited-SVG · MLX / ZeroGPU follow-up |
| 26 | [источник](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) | Gemini 4 Live / Live Translate |
| 27 | [источник](https://github.com/itsmetamike/reshoot-4d) | Reshoot 4D |
| 28 | [источник](https://itsmetamike.github.io/reshoot-4d/) | Reshoot 4D |
| 29 | [источник](https://modulify.ai) | Modulify + templates |
| 30 | [источник](https://landddding.com) | landddding.com · unverified |
| 31 | [источник](https://modulify.ai/templates) | Modulify + templates |
| 32 | [источник](https://motionin.design) | motionin.design |
| 33 | [источник](https://iconly.design) | Iconly · app icon reference library |
| 34 | [источник](https://fontinlogo.com) | Font In Logo |
| 35 | [источник](https://recent.design) | Recent Design |
| 36 | [источник](https://60fps.design) | 60fps.design |
| 37 | [источник](https://footer.design) | Footer.design |
| 38 | [источник](https://backgrounds.supply) | Backgrounds Supply |
| 39 | [источник](https://posts.design) | posts.design |
| 40 | [источник](https://beui.dev) | beUI |
| 41 | [источник](https://wonderlist.design) | Wonderlist |
| 42 | [источник](https://mobbin.com) | Mobbin |
| 43 | [источник](https://logotouse.com) | Logo To Use |
| 44 | [источник](https://paperanimation.ai) | Paper Animation |
| 45 | [источник](https://x.com/diveshnaidoo/status/2127823318170341383) | Simulon / Spaces |
| 46 | [источник](https://play.google.com/store/apps/details?id=com.simulon.simulon) | Simulon / Spaces |
| 47 | [источник](https://apps.apple.com/ua/app/simulon/id6670765943?l=ru) | Simulon / Spaces |

## Учёт и область проверки

Локальный review-ledger: 256 → 284 уникальных записей; это не число испытанных инструментов. Исследование добавляет **0 выполненных испытаний и 0 фильмов**. Прежние 193 film cases и 164 executed trial cases не менялись. В очереди остаются те же lifecycle rows: подборка добавляет лишь необязательные ветви проверок, без автоматического выбора/переоткрытия. Новые приложения не внесены в tested applications и production rankings не изменены. Публичный сайт/релиз/репозиторий не публиковались.

Точные HTTP-результаты, hashes и upstream revisions хранятся в приватном source receipt; просмотр страниц не является проверкой безопасности всего кода, реальным export-тестом или владельческой оценкой качества.
