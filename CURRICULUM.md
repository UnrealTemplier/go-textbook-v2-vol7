# Детальное оглавление Тома 7 (`go-textbook-v2-vol7`)

> **Название тома:** Том 7. Атлас технических собеседований по Go и Backend  
> **Целевая версия Go:** `Go 1.25–1.27` (`go 1.27` в проверке всех примеров и лайвкодинга)  
> **Сквозной проект:** отсутствует (структурированный справочник-атлас по грейдам `Junior → Middle → Senior → Staff`)  
> **Объём:** 10 модулей, **109 тематических карточек** (+ 10 вводных страниц разделов `00. О разделе.md` = **119 файлов**). Целевой бюджет карточки: **500–1 100 слов**, 1–2 контрольных вопроса/задачи с `> [!solution] Показать решение`, текстовая отсылка к каноническому тому серии (`Том 1`–`Том 6`).  
> **Стандарты стиля:** `../STYLE_GUIDE.md` (**80% GoPL / 20% UNIX Memoir**), `../QUOTES_BANK.md`, автопроверка `book/tools/check_style_vol7.py` и `book/tools/verify_go_snippets.py`.

---

## Карта маршрута по грейдам (`Junior → Middle → Senior → Staff`)

| № | Каталог в `sources/` | Грейд | Карточек | Ключевой фокус и проверяемые компетенции |
|---:|---|---|---:|---|
| **1** | `1. Стратегия и анатомия технических собеседований` | **Все грейды** | 6 | Воронка найма в бигтехе и финтехе, матрица ожиданий Junior→Staff, формула ответа Short Answer + Deep Dive, калибровка «не знаю», рубрики Hire/Strong Hire, план подготовки и чтение чужого кода |
| **2** | `2. Junior — Язык Go, типы данных, ошибки и базовая стандартная библиотека` | **Junior** | 14 | Философия Go и `go build`, `var`/`:=`/zero values, `byte`/`rune`/UTF-8/строки, массивы и слайсы (`ptr`/`len`/`cap`), `nil` vs empty slice, мапы и `comparable`, структуры/встраивание/теги, `make` vs `new`, функции и замыкания, методы (`value` vs `pointer`), интерфейсы и композиция, ловушка typed `nil`, `error`/`%w`/`errors.Is`/`errors.As`, `defer`/`panic`/`recover` и база stdlib |
| **3** | `3. Junior — Базовая конкурентность, HTTP, SQL и основы Linux` | **Junior** | 10 | Горутины vs потоки ОС, гонка данных и `go test -race`, `Mutex`/`RWMutex`/`WaitGroup`/`Once`, каналы и аксиомы закрытия, `select` и `context.Context`, базовый `net/http` и `ServeMux 1.22+`, сетевой минимум (TCP/UDP/DNS/HTTP), основы SQL/ACID/B-Tree, `database/sql` и защита от SQLi, процессы/дескрипторы Linux, хеши паролей и TLS |
| **4** | `4. Middle — Внутреннее устройство типов, память и конкурентные паттерны` | **Middle** | 13 | Рост `cap` слайса (Go 1.18+), алиасинг и `a[i:j:k]`, устройство мапы (Swiss Tables 1.24+ vs `hmap`), строки/`strings.Builder`/`unsafe.Slice`/`unsafe.String`, `iface`/`eface` и дженерики, стек vs куча и `-gcflags=-m`, выравнивание структур и кэш-линии, устройство `hchan`, ловушки `select` (`break Loop`) и таймеров Go 1.23+, утечки горутин, `sync.Pool`/`sync.Map`, `errgroup`/`singleflight`, паттерны конкурентности, тестирование и фаззинг |
| **5** | `5. Middle — Промышленный бэкенд, базы данных, брокеры и безопасность` | **Middle** | 13 | `http.Client`/`Transport`/Keep-Alive, HTTP/2, HTTP/3 и gRPC/Protobuf vs REST/GraphQL, WebSocket/SSE/Graceful Shutdown, уровни изоляции транзакций и аномалии, MVCC/WAL/VACUUM (PostgreSQL vs InnoDB), индексы (B-Tree, GIN, GiST, BRIN) и `EXPLAIN ANALYZE`, блокировки БД (`FOR UPDATE`, `SKIP LOCKED`), пулы `pgx` и миграции, репликация/шардирование, Kafka, RabbitMQ/NATS, семантики доставки и Transactional Outbox, OAuth2/OIDC/JWT, mTLS/OWASP/`CrossOriginProtection`/`regexp` RE2 |
| **6** | `6. Senior — Go Runtime, планировщик GMP, GC и модель памяти` | **Senior** | 13 | Архитектура рантайма (`sysmon`, `netpoller`, сигналы), системные вызовы и цена CGO, планировщик GMP (LRQ/GRQ, work stealing, handoff), кооперативное/асинхронное вытеснение и контейнерный `GOMAXPROCS`, аллокатор (`mcache`/`mcentral`/`mheap`), Tri-Color GC / Hybrid Write Barrier / STW / pacer, тюнинг `GOGC` и `GOMEMLIMIT`, Go Memory Model и `happens-before`, `sync/atomic`/lock-free и миф об ABA в Go с GC, `pprof`, `go tool trace`/`b.Loop()`/Zero-Alloc, Delve/Core Dumps/`GODEBUG`, Linux под Go (`epoll`, сокеты, page cache, `vfork`, cgroups) |
| **7** | `7. Senior — System Design, распределённые системы и Highload` | **Senior** | 12 | Методика System Design (FR/NFR, SLA/SLO/SLI, capacity planning), масштабирование/L4-L7 балансировка/Service Discovery, кэширование и CDN (stampede/penetration/инвалидация), монолит/микросервисы/API Gateway/BFF, отказоустойчивость (Circuit Breaker, Retry+Jitter, Bulkhead, Load Shedding), CAP/PACELC/кворумы/Raft, распределённые блокировки и fencing tokens, Saga vs 2PC и Eventual Consistency, распределённый Rate Limiter и Idempotency-Key, кейс FinTech (платёжный шлюз, double spending), кейс Highload (matching engine, feed handlers), кейс Data (real-time аналитика, антифрод) |
| **8** | `8. Эволюция Go 1.24–1.27 на собеседованиях` | **Middle–Staff** | 8 | Итераторы `iter.Seq`/`iter.Seq2`/`iter.Pull` и `unique`; Go 1.24 (`Swiss Tables`, `weak.Pointer`, `runtime.AddCleanup`, `os.Root`, `omitzero`); Go 1.25 (container-aware `GOMAXPROCS`, `WaitGroup.Go`, `CrossOriginProtection`, `reflect.TypeAssert`); `testing/synctest` (виртуальные часы и пузырь горутин); `runtime/trace.FlightRecorder` и профилировщик `goroutineleak`; Go 1.26 (`new(expr)`, `errors.AsType`, `slog.NewMultiHandler`, `bytes.Buffer.Peek`); Green Tea GC, ускорение малых аллокаций и Zero-GC; Go 1.27 (`encoding/json/v2`, `uuid`, `RowsColumnScanner`, `crypto/hpke`, `crypto/mldsa`) |
| **9** | `9. Практикум лайвкодинга — типовые задачи на Go` | **Junior–Senior** | 10 | Worker Pool с отменой и Graceful Shutdown; Rate Limiter (Token Bucket и Sliding Window); Generic LRU-кэш (`cap <= 0`) и `weak.Pointer`; In-Memory Pub/Sub Broker без гонок; Consistent Hashing (защита пустого кольца); Pipeline/Fan-In/Fan-Out/`or-channel`; Concurrent Map-Reduce (для любого `len`) и барьер; Retry+Jitter и Circuit Breaker; Singleflight и TTL-кэш; потоковый CSV без гонок и задачи «Найди баг на код-ревью» |
| **10** | `10. Staff — Архитектурное лидерство, поведенческое интервью и финальный чеклист` | **Senior–Staff** | 10 | Система под 1M RPS и снижение p99 со 100 до 10 мс; оптимизация GC и Zero-GC архитектура; Production Debugging без даунтайма и культура Performance Engineering; Capacity Planning, FinOps и ROI; Zero-Downtime Migrations, канареечный деплой и Disaster Recovery; Self-Healing, распределённый монолит и TLA+; поведенческое интервью по STAR; инженерное лидерство (Code Review, наставничество, инциденты, выгорание); матрица самопроверки Junior→Staff; план последних 7 дней и вопросы компании |

---

## Полный поглавный реестр карточек (109 карточек)

### Модуль 1. `1. Стратегия и анатомия технических собеседований` (`[Все грейды]`, 6 карточек)
1. `1. Этапы Go-интервью в бигтехе и финтехе — от скрининга до bar-raiser.md`
2. `2. Матрица ожиданий по грейдам — Junior, Middle, Senior и Staff.md`
3. `3. Формула ответа — Short Answer, Deep Dive и как не переговорить интервьюера.md`
4. `4. Как говорить не знаю и выходить из сложных ситуаций.md`
5. `5. Рубрики оценки — Strong Hire, Hire, No Hire и красные флаги.md`
6. `6. План подготовки, чтение чужого кода и тренировка на мок-интервью.md`

### Модуль 2. `2. Junior — Язык Go, типы данных, ошибки и базовая стандартная библиотека` (`[Junior]`, 14 карточек)
1. `1. Философия Go, статическая типизация и жизненный цикл go build.md`
2. `2. Переменные, var против короткого объявления, области видимости и zero values.md`
3. `3. Базовые типы, byte, rune, UTF-8 и неизменяемость строк.md`
4. `4. Массивы и слайсы — ptr, len, cap, append и copy.md`
5. `5. Nil-слайс против пустого слайса и ловушки сериализации JSON.md`
6. `6. Мапы — основы, порядок обхода, типы ключей и comparable.md`
7. `7. Структуры, сравнение через ==, встраивание и теги полей.md`
8. `8. make против new и передача значений против указателей.md`
9. `9. Функции первого класса, вариативные параметры и замыкания.md`
10. `10. Методы — получатель-значение против получателя-указателя и наборы методов.md`
11. `11. Интерфейсы, неявная реализация и композиция вместо наследования.md`
12. `12. Ловушка типизированного nil в интерфейсе и утверждение типа.md`
13. `13. Ошибки как значения — %w, errors.Is, errors.As и сторожевые ошибки.md`
14. `14. defer, panic, recover и базовые пакеты стандартной библиотеки.md`

### Модуль 3. `3. Junior — Базовая конкурентность, HTTP, SQL и основы Linux` (`[Junior]`, 10 карточек)
1. `1. Горутины против потоков ОС — стек 2 КБ и конкурентность против параллелизма.md`
2. `2. Гонка данных и состояние гонки — детектор go test -race.md`
3. `3. sync.Mutex, sync.RWMutex, sync.WaitGroup и sync.Once.md`
4. `4. Каналы — небуферизированные против буферизированных и аксиомы закрытия.md`
5. `5. Оператор select, таймауты и отмена операций через context.Context.md`
6. `6. Базовый HTTP-сервер на net_http и маршрутизатор ServeMux 1.22+.md`
7. `7. Сетевой минимум бэкендера — TCP, UDP, DNS и цикл HTTP-запроса.md`
8. `8. Основы SQL, транзакции ACID и зачем нужны B-Tree индексы.md`
9. `9. Работа с database_sql — пул соединений, sql.ErrNoRows и защита от SQL-инъекций.md`
10. `10. Минимум по Linux и безопасности — процессы, дескрипторы, хеши паролей и TLS.md`

### Модуль 4. `4. Middle — Внутреннее устройство типов, память и конкурентные паттерны` (`[Middle]`, 13 карточек)
1. `1. Рост ёмкости слайса (Go 1.18+), алиасинг и трёхиндексный срез.md`
2. `2. Устройство мапы — Swiss Tables в Go 1.24+ против классической hmap.md`
3. `3. Строки, []byte, strings.Builder и безопасные unsafe.Slice и unsafe.String.md`
4. `4. Внутренности интерфейсов (iface и eface), дженерики и псевдонимы типов.md`
5. `5. Стек против кучи и анализ побега — чтение go build -gcflags=-m.md`
6. `6. Выравнивание полей структур, padding и кэш-линии процессора.md`
7. `7. Внутреннее устройство канала (hchan) — кольцевой буфер, sendq и recvq.md`
8. `8. Ловушки select и дренажа каналов — метка break Loop и таймеры Go 1.23+.md`
9. `9. Утечки горутин — причины, предотвращение и диагностика.md`
10. `10. sync.Pool и sync.Map — устройство и границы применимости.md`
11. `11. errgroup и singleflight — координация запросов без лавины в БД.md`
12. `12. Паттерны конкурентности — Pipeline, Fan-In, Fan-Out, Worker Pool и семафор.md`
13. `13. Тестирование конкурентного кода — моки, table-driven, httptest и фаззинг.md`

### Модуль 5. `5. Middle — Промышленный бэкенд, базы данных, брокеры и безопасность` (`[Middle]`, 13 карточек)
1. `1. http.Client, http.Transport, Keep-Alive и утечки соединений.md`
2. `2. HTTP_2, HTTP_3 и gRPC с Protocol Buffers против REST и GraphQL.md`
3. `3. WebSocket, SSE, Long Polling и корректный Graceful Shutdown.md`
4. `4. Уровни изоляции транзакций и аномалии — от Dirty Read до Write Skew.md`
5. `5. MVCC, WAL, VACUUM в PostgreSQL и сравнение с MySQL InnoDB.md`
6. `6. Индексы B-Tree, GIN, GiST, BRIN, покрывающие индексы и чтение EXPLAIN ANALYZE.md`
7. `7. Блокировки в БД (FOR UPDATE, SKIP LOCKED), пулы pgx и Go-миграции.md`
8. `8. Репликация, replication lag, шардирование и партиционирование таблиц.md`
9. `9. Apache Kafka — партиции, Consumer Groups, коммит offset и ребалансировка.md`
10. `10. RabbitMQ и NATS — Exchanges, ACK, DLQ, Prefetch и выбор брокера.md`
11. `11. Семантики доставки, идемпотентность, Backpressure и Transactional Outbox.md`
12. `12. OAuth2_OIDC, ловушки JWT и управление сессиями.md`
13. `13. mTLS, OWASP Top 10, CrossOriginProtection и почему regexp в Go не боится ReDoS.md`

### Модуль 6. `6. Senior — Go Runtime, планировщик GMP, GC и модель памяти` (`[Senior]`, 13 карточек)
1. `1. Архитектура Go Runtime — sysmon, netpoller, сигналы и стек вызовов.md`
2. `2. Системные вызовы и цена CGO — почему вызов C бьёт по планировщику.md`
3. `3. Планировщик GMP — локальные и глобальная очереди, Work Stealing и handoff.md`
4. `4. Вытеснение горутин — кооперативное, асинхронное и контейнерный GOMAXPROCS.md`
5. `5. Аллокатор памяти Go — mcache, mcentral, mheap и классы размеров.md`
6. `6. Сборщик мусора — Tri-Color Marking, Hybrid Write Barrier, STW и pacer.md`
7. `7. Тюнинг GC — формула GOGC, мягкий лимит GOMEMLIMIT и балласт.md`
8. `8. Модель памяти Go (Go Memory Model) и отношение happens-before.md`
9. `9. sync_atomic, lock-free алгоритмы и миф о проблеме ABA в Go с GC.md`
10. `10. Профилирование через pprof — CPU, heap, allocs, mutex, block и goroutine.md`
11. `11. go tool trace, бенчмарки с b.Loop(), benchstat и оптимизация Zero-Alloc.md`
12. `12. Отладка в продакшене — Delve, Core Dumps, GODEBUG и runtime_metrics.md`
13. `13. Linux под капотом Go — epoll ET и LT, сетевые сокеты, page cache, vfork и cgroups.md`

### Модуль 7. `7. Senior — System Design, распределённые системы и Highload` (`[Senior]`, 12 карточек)
1. `1. Методика секции System Design — FR, NFR, SLA_SLO_SLI и расчёт ёмкости.md`
2. `2. Масштабирование, L4 и L7 балансировка нагрузки и Service Discovery.md`
3. `3. Кэширование и CDN — стратегии, Cache Stampede, Penetration и инвалидация.md`
4. `4. Монолит, модульный монолит, микросервисы, API Gateway и паттерн BFF.md`
5. `5. Отказоустойчивость — Circuit Breaker, Retry с Jitter, Bulkhead и Load Shedding.md`
6. `6. CAP, PACELC, кворумы и консенсус Raft в распределённых системах.md`
7. `7. Распределённые блокировки, Redlock, fencing tokens и защита от split-brain.md`
8. `8. Распределённые транзакции — Saga против 2PC, Inbox и Eventual Consistency.md`
9. `9. Проектирование распределённого Rate Limiter и ключей идемпотентности.md`
10. `10. Кейс FinTech — платёжный шлюз, двойная запись и защита от double spending.md`
11. `11. Кейс Highload — биржевой Matching Engine и обработка потоков котировок.md`
12. `12. Кейс Data — система real-time аналитики и антифрод в реальном времени.md`

### Модуль 8. `8. Эволюция Go 1.24–1.27 на собеседованиях` (`[Middle–Staff]`, 8 карточек)
1. `1. Итераторы Go 1.23+ (iter.Seq, iter.Seq2, iter.Pull) и пакет unique.md`
2. `2. Go 1.24 на практике — Swiss Tables, weak.Pointer, runtime.AddCleanup и os.Root.md`
3. `3. Go 1.25 в продакшене — Container-Aware GOMAXPROCS, WaitGroup.Go и CrossOriginProtection.md`
4. `4. Детерминированные тесты конкурентности — testing_synctest в Go 1.25–1.27.md`
5. `5. Наблюдаемость рантайма — runtime_trace.FlightRecorder и профилировщик goroutineleak.md`
6. `6. Go 1.26 в прикладном коде — new(expr), errors.AsType, slog.MultiHandler и Buffer.Peek.md`
7. `7. Green Tea GC, ускорение малых аллокаций и паттерны Zero_GC в Go 1.25–1.27.md`
8. `8. Go 1.27 в stdlib — encoding_json_v2, uuid, RowsColumnScanner и постквантовая криптография.md`

### Модуль 9. `9. Практикум лайвкодинга — типовые задачи на Go` (`[Junior–Senior]`, 10 карточек)
1. `1. Worker Pool с контекстной отменой и Graceful Shutdown.md`
2. `2. Rate Limiter — Token Bucket и Sliding Window без гонок.md`
3. `3. Потокобезопасный Generic LRU-кэш и кэш на weak.Pointer.md`
4. `4. In-Memory Pub_Sub Broker с безопасной отпиской под нагрузкой.md`
5. `5. Consistent Hashing с виртуальными узлами и защитой пустого кольца.md`
6. `6. Pipeline, Fan-In, Fan-Out и паттерн or-channel.md`
7. `7. Concurrent Map-Reduce для любого числа элементов и барьер.md`
8. `8. Retry с Exponential Backoff, Jitter и минимальный Circuit Breaker.md`
9. `9. Реализация Singleflight и кэша с TTL и фоновой очисткой.md`
10. `10. Потоковая обработка CSV и задачи Найди баг на код-ревью.md`

### Модуль 10. `10. Staff — Архитектурное лидерство, поведенческое интервью и финальный чеклист` (`[Senior–Staff]`, 10 карточек)
1. `1. Проектирование под 1M RPS и снижение p99 latency со 100 до 10 мс.md`
2. `2. Оптимизация GC в гигантских сервисах и архитектура Zero_GC.md`
3. `3. Production Debugging без даунтайма и культура Performance Engineering.md`
4. `4. Capacity Planning, FinOps и оценка ROI архитектурных изменений.md`
5. `5. Zero-Downtime Migrations, канареечный деплой и Disaster Recovery.md`
6. `6. Self-Healing системы, борьба с распределённым монолитом и TLA+.md`
7. `7. Поведенческое интервью по STAR — сложный проект, провалы и конфликты.md`
8. `8. Инженерное лидерство — Code Review, наставничество, оценка задач и инциденты.md`
9. `9. Матрица самопроверки готовности — Junior, Middle, Senior и Staff.md`
10. `10. План последних 7 дней до интервью и сильные вопросы компании.md`

---

## Реестр Zero Knowledge Loss (28 донорских файлов М22 → 109 карточек Тома 7)

| Исходный файл `~/work/go-textbook/sources/22. Вопросы и ответы с собеседований по Go (Теория)/` | Целевые модули и карточки в Томе 7 |
|---|---|
| `01. Введение и стратегия подготовки.md` | Модуль 1 (карточки 1–6) |
| `02. Основы Go. База.md` | Модуль 2 (карточки 1–3, 8), Модуль 8 (карточки 1, 6) |
| `03. Типы данных, slice, map, string.md` | Модуль 2 (карточки 3–7), Модуль 4 (карточки 1–3, 10), Модуль 8 (карточка 2) |
| `04. Функции, методы, интерфейсы.md` | Модуль 2 (карточки 9–12), Модуль 4 (карточка 4) |
| `05. Ошибки, defer, panic recover.md` | Модуль 2 (карточки 13–14), Модуль 8 (карточка 6) |
| `06. Память. Stack, Heap, Escape Analysis.md` | Модуль 4 (карточки 3, 5–6), Модуль 6 (карточка 5) |
| `07. Runtime Go. Общая архитектура.md` | Модуль 6 (карточки 1–4) |
| `08. Сборщик мусора GC.md` | Модуль 6 (карточки 6–7), Модуль 8 (карточка 7), Модуль 10 (карточка 2) |
| `09. Планировщик и GMP модель.md` | Модуль 6 (карточки 3–4), Модуль 8 (карточка 3) |
| `10. Горутины и базовая конкурентность.md` | Модуль 3 (карточки 1–3), Модуль 4 (карточка 9) |
| `11. Каналы и синхронизация.md` | Модуль 3 (карточки 4–5), Модуль 4 (карточки 7–8, 12) |
| `12. Продвинутая конкурентность.md` | Модуль 4 (карточки 10–12), Модуль 6 (карточка 9), Модуль 8 (карточка 4) |
| `13. Memory Model и happens before.md` | Модуль 6 (карточки 8–9) |
| `14. Производительность и оптимизация.md` | Модуль 4 (карточки 3, 6), Модуль 6 (карточка 11), Модуль 8 (карточка 7), Модуль 10 (карточки 1–2) |
| `15. Профилирование и отладка.md` | Модуль 6 (карточки 10–12), Модуль 8 (карточка 5), Модуль 10 (карточка 3) |
| `16. Стандартная библиотека.md` | Модуль 2 (карточка 14), Модуль 4 (карточка 13), Модуль 5 (карточка 13), Модуль 8 (карточки 2, 4, 6, 8) |
| `17. HTTP и сетевое взаимодействие.md` | Модуль 3 (карточки 6–7), Модуль 5 (карточки 1–3) |
| `18. Базы данных. Теория.md` | Модуль 3 (карточка 8), Модуль 5 (карточки 4–6, 8) |
| `19. Базы данных в Go.md` | Модуль 3 (карточка 9), Модуль 5 (карточки 6–8), Модуль 8 (карточка 8) |
| `20. Очереди и брокеры.md` | Модуль 5 (карточки 9–11) |
| `21. System Design. База.md` | Модуль 7 (карточки 1–6) |
| `22. System Design. Highload и FinTech.md` | Модуль 7 (карточки 5–12) |
| `23. Linux и ОС.md` | Модуль 3 (карточка 10), Модуль 6 (карточка 13) |
| `24. Безопасность.md` | Модуль 3 (карточка 10), Модуль 5 (карточки 12–13), Модуль 8 (карточка 8) |
| `25. Практические задачи.md` | Модуль 9 (карточки 1–10) |
| `26. Поведенческие и архитектурные вопросы.md` | Модуль 10 (карточки 7–8) |
| `27. Вопросы уровня Senior и Staff.md` | Модуль 10 (карточки 1–6) |
| `28. Финальный чеклист.md` | Модуль 10 (карточки 9–10) |

---

## Реестр исправленных ошибок скаут-отчёта (`22-gemini-scout.md`) и закрытых пробелов

- **High 1–8:**
  1. Дренаж канала через `break DrainLoop` / `return` (Модуль 4, карточка 8).
  2. Проверка `*runtime.PanicNilError` через type assertion `r.(*runtime.PanicNilError)` вместо некомпилируемого `errors.Is(r, runtime.PanicNilError)` (Модуль 2, карточка 14).
  3. Защита пустого кольца `if len(c.ring) == 0` в Consistent Hashing (Модуль 9, карточка 5).
  4. Исправленный `ConcurrentMapReduce[T, U any]` без лишнего типа `V`, с обработкой пустого входа и `len(input) < NumCPU` (Модуль 9, карточка 7).
  5. Защитное копирование среза подписчиков под `RLock` (`slices.Clone`) в `Broker.Publish` (Модуль 9, карточка 4).
  6. Запрет смешивать `csv.Reader.ReuseRecord = true` с передачей среза в канал воркерам без `slices.Clone` (Модуль 9, карточка 10).
  7. Инициализация `lastUpdate: time.Now()` и `tokens` в конструкторе `TokenBucket` (Модуль 9, карточка 2).
  8. Точное описание поведения `recover()` при повторной панике в `defer` без вымышленного «panic wrapping» (Модуль 2, карточка 14).
- **Medium 1–9:**
  1. Формула роста слайсов (порог 256 и плавный рост) — с **Go 1.18** (Модуль 4, карточка 1).
  2. Удаление из мапы помечает слот/tombstone, без сдвига элементов в бакете (Модуль 4, карточка 2).
  3. `singleflight.Do` использует `sync.WaitGroup` (каналы только в `DoChan`) (Модуль 4, карточка 11).
  4. `db.QueryRow()` удерживает соединение до `Row.Scan()` (Модуль 3, карточка 9).
  5. `regexp` в Go построен на RE2 ($O(n)$) и защищён от ReDoS (Модуль 5, карточка 13).
  6. `os/exec` в Linux применяет `clone`/`vfork` + `execve`, а не полный `fork` (Модуль 6, карточка 13).
  7. Синхронное и GC-безопасное поведение `time.After`/`time.Timer` в Go 1.23+ против старой ловушки Go ≤1.22 (Модуль 4, карточка 8).
  8. Почему наивный стек Трейбера в Go с GC не страдает от ABA-проблемы указателей, а с `sync.Pool` / ручным переиспользованием — страдает (Модуль 6, карточка 9).
  9. Безопасный сброс таймера `timer.Reset` в цикле (Модуль 4, карточка 8).
- **Low 1–6 & 4 Blind Spots:**
  - Замена `reflect.SliceHeader`/`StringHeader` на `unsafe.Slice`/`unsafe.String`, отказ от `io/ioutil`, валидация `cap <= 0` в Generic LRU, исправление опечаток.
  - Закрыты все 4 пробела: итераторы `iter` (Модуль 8, к. 1), `testing/synctest` (Модуль 8, к. 4), `weak.Pointer` (Модуль 8, к. 2 и Модуль 9, к. 3), Zero-GC и арены/off-heap буферы (Модуль 8, к. 7 и Модуль 10, к. 2).
