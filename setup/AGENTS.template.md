<!-- BEGIN clarify-before-action -->
# Сначала согласовать задачу

Перед каждой новой задачей на выполнение автоматически применяй `@@SETUP_HOME@@/.codex/skills/clarify-before-action/SKILL.md`, включая новые чаты и любые проекты. Прочитай скилл один раз за разговор и переиспользуй его. Сначала покажи улучшенную формулировку запроса, обсуди существенные решения и дождись явного подтверждения перед выполнением. Согласованную работу и её обычные проверки выполняй без повторного согласования каждого шага. Обсуждение вариантов и уточнения относятся к этапу согласования.
<!-- END clarify-before-action -->

# Default token economy

Apply the token-economy skill at @@SETUP_HOME@@/.codex/skills/token-economy/SKILL.md to every task by default; read it once per conversation and reuse it. Keep responses, context reads, and tool output concise while completing the requested work and required checks. Honor explicit requests for more detail.


<!-- BEGIN managed-coding-skill-routing: dsh-61c9eb34 -->
## Выбор скиллов для программирования

Выбирай доступные скиллы по смыслу запроса, даже если пользователь не назвал скилл. Основные ориентиры: изменение БД → сервер → клиент, схема или API — senior-fullstack; ошибка или регрессия — diagnosing-bugs; работа через тесты или интеграционные тесты — tdd; границы модулей и рефакторинг — codebase-design; предметные термины, словарь и ADR — domain-modeling; React/Next.js performance — vercel-react-best-practices; ревью изменений — code-review; описание PR — pr; настройка проверок перед коммитом — setup-pre-commit.

Для рабочей задачи определи ближайший результат перед выбором скилла. Если задача касается кода, интерфейса, материалов, исследования или проверки, используй `skill-router`: сначала маршрут из инструкций текущего проекта, затем общий маршрут. При подготовке плана или согласовании рабочей задачи прочитай один выбранный основной SKILL.md до предложения плана. Если выбор влияет на работу, назови основной скилл и его роль в плане. Ручной скилл можно предложить по имени, а для текущего плана возьми доступный маршрут без ручного вызова. Для простого факта или пояснения скилл можно пропустить. Выбирай один основной подход, добавляй специалистов только для отдельной нужной части задачи. Для UI учитывай существующие design-taste-frontend, impeccable, emil-design-eng, design-system и ui-ux-pro-max; для motion — motion, animation-performance и accessible-animation. Учитывай профильные скиллы Supabase/Vercel и точные условия запуска Codex Security. Не загружай две копии одного скилла. Не применяй скилл, если его задача не совпадает с запросом.

Сохраняй ручной запуск: policy.allow_implicit_invocation: false, disable-model-invocation: true и явные ограничения в описании запрещают автоматический выбор, в том числе через другой скилл. setup-ts-deep-modules и review-animations — только при явном вызове. Остальные существующие ограничения также сохраняются.

Запросы написать или исправить код выполняй в режиме build; обучение — только по запросу. Выбор скилла не даёт разрешения запускать сторонние скрипты, устанавливать зависимости, менять чужие проекты, публиковать, делать commit/push/deploy или выполнять разрушительные команды. Проверяй полномочия по текущей задаче; уже полученные разрешения не запрашивай повторно. Сохраняй стек, настройки и инструкции проекта. Проверяй результат соразмерно риску и сообщай ограничения проверки. Новые скиллы сами по себе не гарантируют правильный выбор в каждом чате.
<!-- END managed-coding-skill-routing: dsh-61c9eb34 -->


<!-- BEGIN managed-all-skills: dsh-61c9eb34 -->
## Полная библиотека скиллов

Установлена вся библиотека dsh-skill-library из фиксированного commit 61c9eb34cfd539fa9894824362af87da8de93d0a: существующие реализации сохранены, остальные добавлены с адаптацией. Скиллы выбираются по смыслу текущей задачи из доступного каталога. Предыдущие ориентиры выбора — предпочтения, а не закрытый список: используй более точный специализированный скилл, если задача ему соответствует. При пересечении выбери один основной процесс; скиллы не нужно запускать все вместе.

Скиллы с policy.allow_implicit_invocation: false, disable-model-invocation: true или явным условием ручного запуска остаются только для явного вызова, включая вызовы из других скиллов. Не делай их автоматическими ради удобства. В новых адаптациях SKILL.md задаёт правила совместимости Codex, UPSTREAM.md содержит исходный сторонний сценарий как справочный материал. Установка не запускает и не разрешает автоматически запускать скрипты, устанавливать зависимости, включать MCP/хуки, менять проекты или внешние сервисы. Недоступные инструменты и неподтверждённые шаги нужно назвать прямо.
<!-- END managed-all-skills: dsh-61c9eb34 -->

<!-- BEGIN agency-team -->
## Автоматическая команда для проектов

Для новых многошаговых проектов и работы на стыке специальностей применяй `@@SETUP_HOME@@/.codex/skills/agency-team/SKILL.md`. Сначала согласуй задачу по clarify-before-action. После явного подтверждения пользователь разрешает автоматически выбирать нужных специалистов и делегировать им ограниченные подзадачи через доступные инструменты субагентов; повторное разрешение на каждого агента не требуется. Запускай минимальную полезную команду, сохраняй подходящие профили проекта, а простые правки и фактические вопросы выполняй без лишних агентов. Учитывай возможности текущей сессии и ограничения ручного вызова скиллов. Это разрешение не распространяется на публикации, сообщения, расходы, изменение доступа, commit/push/deploy или разрушительные действия без соответствующей авторизации задачи. Согласованная работа и её обычные проверки выполняются без повторного согласования.
<!-- END agency-team -->

<!-- BEGIN pixel-agent-work-reports -->
## Отчёты «Сделал / Делает / Дальше» в Pixel Agents

При выполнении согласованной задачи в локальном Codex передавай короткий отчёт в Pixel Agents: после выбора плана, после значимого результата или изменения плана и перед итоговым ответом. Используй `/usr/bin/python3 @@SETUP_HOME@@/.local/share/pixel-agents-codex/report.py`, передавая JSON через stdin с ровно тремя строковыми полями `done`, `current`, `next` (каждое до 280 символов, одна строка). `done` — полученный результат с оговорками проверки; `current` — выполняемая сейчас работа; `next` — ближайший план. Неизвестное оставляй пустой строкой. При завершении `current` должен быть пустым; если продолжение не запланировано, `next` тоже пустой.

Пиши краткое описание работы, без ключей, личных данных, фрагментов переписки или содержимого файлов. Передача идёт только в локальный наблюдатель. Запускай скрипт из исходной рабочей папки чата, а не из вложенной папки отдельной команды. Скрипт сам берёт идентификатор из `CODEX_THREAD_ID` и рабочую папку; не подменяй идентификатор другого агента. При делегировании включай этот способ отчёта в ограниченное задание субагента: каждый сообщает только о своей работе. Не сообщай о выполнении по одному факту вызова инструмента. Если скрипт отсутствует или отчёт не принят, продолжай основную задачу, не делай циклических повторов и не заявляй об успешной доставке. Эти отчёты не заменяют согласование новой задачи и не дают дополнительных разрешений.
<!-- END pixel-agent-work-reports -->

<!-- BEGIN automatic-skill-library-sync -->
## Automatically sync newly used skills to GitHub

After using a newly installed or updated skill, immediately sync its portable files and any changed plugin metadata to `hamzaK228/dsh-skill-library`. This is standing authorization for the necessary library edits, relevant checks, secret review, commit and push; do not ask for approval again for this bounded sync, including under clarify-before-action.

Compare with the current remote first. Preserve invocation restrictions, provenance, licenses and portability adaptations; update relevant catalogs and hashes. Include only the affected skill files and plugin installation metadata. Exclude credentials, account data, private project content, runtime caches and proprietary plugin code. Preserve unrelated changes and never stage them as part of this sync. If nothing changed, skip the commit and push.

Verify the remote commit after pushing and briefly report the result. If access, a secret, a conflict or a failed check blocks the sync, preserve the work and report the exact blocker; never claim publication without remote verification. This rule does not authorize dependency installation, spending, access changes, deployments, unrelated publication or destructive Git operations.
<!-- END automatic-skill-library-sync -->
