#!/usr/bin/env python3
"""
book/tools/generate_covers.py
Генерация 10 обложек разделов Тома 7 в едином стиле инженерного чертежа
(Bell Labs Technical Journal / Blueprint, 1200×675, светлый фон #fcfaf5 + тёмные линии + акценты #0369a1 и #c2410c,
invert_dark = true, license = "own") и обновление соответствующих media/credits.toml.
"""

import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)

from engine.media import load_credits  # noqa: E402


def toml_str(value: str) -> str:
    s = value.replace("\\", "\\\\").replace('"', '\\"')
    s = re.sub(r"[\x00-\x1f\x7f]", lambda m: "\\u%04x" % ord(m.group()), s)
    return f'"{s}"'


def credits_block(name: str, entry: dict, comments: list[str]) -> str:
    lines = [f"[{toml_str(name)}]"]
    lines += [f"# {c}" for c in comments]
    for key in ("caption", "alt", "author", "license", "license_url", "source", "modified"):
        if entry.get(key):
            lines.append(f"{key} = {toml_str(entry[key])}")
    if entry.get("invert_dark"):
        lines.append("invert_dark = true")
    return "\n".join(lines) + "\n"


def write_credits(path: str, name: str, block: str) -> None:
    text = ""
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fp:
            text = fp.read()
    header = f"[{toml_str(name)}]"
    lines = text.splitlines(keepends=True)
    start = next((i for i, ln in enumerate(lines) if ln.strip() == header), None)
    if start is not None:
        end = next((i for i in range(start + 1, len(lines)) if lines[i].lstrip().startswith("[")), len(lines))
        lines[start:end] = []
        text = "".join(lines)
    text = text.rstrip("\n")
    text = (text + "\n\n" if text else "") + block
    with open(path, "w", encoding="utf-8", newline="\n") as fp:
        fp.write(text)


HEADER = '''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675">
  <defs>
    <pattern id="minorGrid" width="25" height="25" patternUnits="userSpaceOnUse">
      <path d="M 25 0 L 0 0 0 25" fill="none" stroke="#e2e8f0" stroke-width="0.8"/>
    </pattern>
    <pattern id="majorGrid" width="125" height="125" patternUnits="userSpaceOnUse">
      <rect width="125" height="125" fill="url(#minorGrid)"/>
      <path d="M 125 0 L 0 0 0 125" fill="none" stroke="#cbd5e1" stroke-width="1.4"/>
    </pattern>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#1e293b"/>
    </marker>
    <marker id="arrowBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#0369a1"/>
    </marker>
    <marker id="arrowOrange" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#c2410c"/>
    </marker>
  </defs>
  <style>
    .bg { fill: #fcfaf5; }
    .frame { fill: none; stroke: #1e293b; stroke-width: 2.5; }
    .inner-frame { fill: none; stroke: #475569; stroke-width: 1; }
    .box { fill: #ffffff; stroke: #1e293b; stroke-width: 2; }
    .box-accent { fill: #f0f9ff; stroke: #0369a1; stroke-width: 2.2; }
    .box-warm { fill: #fff7ed; stroke: #c2410c; stroke-width: 2.2; }
    .box-dark { fill: #f1f5f9; stroke: #334155; stroke-width: 2; }
    .line { fill: none; stroke: #1e293b; stroke-width: 2.2; }
    .line-blue { fill: none; stroke: #0369a1; stroke-width: 2.4; }
    .line-orange { fill: none; stroke: #c2410c; stroke-width: 2.4; }
    .line-dash { fill: none; stroke: #64748b; stroke-width: 1.6; stroke-dasharray: 6 4; }
    .title { font-family: "JetBrains Mono", "Fira Code", monospace; font-size: 22px; font-weight: 700; fill: #0f172a; }
    .sub { font-family: "Inter", "IBM Plex Sans", sans-serif; font-size: 14.5px; fill: #334155; }
    .mono { font-family: "JetBrains Mono", "Fira Code", monospace; font-size: 14px; fill: #0f172a; }
    .mono-bold { font-family: "JetBrains Mono", "Fira Code", monospace; font-size: 15px; font-weight: 700; fill: #0f172a; }
    .mono-blue { font-family: "JetBrains Mono", "Fira Code", monospace; font-size: 14px; font-weight: 700; fill: #0369a1; }
    .mono-orange { font-family: "JetBrains Mono", "Fira Code", monospace; font-size: 14px; font-weight: 700; fill: #c2410c; }
    .label { font-family: "Inter", "IBM Plex Sans", sans-serif; font-size: 13px; fill: #475569; }
    .stamp { font-family: "JetBrains Mono", "Fira Code", monospace; font-size: 11px; fill: #475569; letter-spacing: 0.5px; }
  </style>
  <rect width="1200" height="675" class="bg"/>
  <rect x="25" y="25" width="1150" height="625" fill="url(#majorGrid)"/>
  <rect x="25" y="25" width="1150" height="625" class="frame"/>
  <rect x="31" y="31" width="1138" height="613" class="inner-frame"/>
'''


def footer_block(code: str, title: str, subtitle: str) -> str:
    return f'''
  <rect x="31" y="31" width="1138" height="68" fill="#f8fafc" stroke="#1e293b" stroke-width="1.5"/>
  <rect x="31" y="31" width="135" height="68" fill="#0369a1"/>
  <text x="98" y="72" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="22" font-weight="700" fill="#ffffff">{code}</text>
  <text x="188" y="61" class="title">{title}</text>
  <text x="188" y="84" class="sub">{subtitle}</text>

  <rect x="745" y="592" width="424" height="52" fill="#f8fafc" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="900" y1="592" x2="900" y2="644" stroke="#475569" stroke-width="1"/>
  <line x1="1055" y1="592" x2="1055" y2="644" stroke="#475569" stroke-width="1"/>
  <text x="822" y="613" text-anchor="middle" class="stamp">GO-TEXTBOOK-V2</text>
  <text x="822" y="632" text-anchor="middle" class="mono-blue">VOL.7 · GO 1.25–1.27</text>
  <text x="977" y="613" text-anchor="middle" class="stamp">ЛИСТ / ЧЕРТЁЖ</text>
  <text x="977" y="632" text-anchor="middle" class="mono">{code}</text>
  <text x="1112" y="613" text-anchor="middle" class="stamp">МАСШТАБ</text>
  <text x="1112" y="632" text-anchor="middle" class="mono">1 : 1</text>
</svg>
'''


COVERS = [
    {
        "dir": "sources/1. Стратегия и анатомия технических собеседований",
        "filename": "cover-module-01-strategy.svg",
        "code": "MOD 01",
        "title": "СТРАТЕГИЯ И АНАТОМИЯ СОБЕСЕДОВАНИЙ",
        "subtitle": "6 карточек: воронка найма, матрица Junior→Staff, Short Answer + Deep Dive, рубрики и план подготовки",
        "caption": "Инженерная карта Модуля 1: этапы отбора, рубрики оценки и траектория ответа кандидата",
        "alt": "Инженерный чертёж Модуля 1: воронка собеседования от скрининга до Bar-Raiser и формула ответа",
        "body": '''
  <rect x="60" y="135" width="335" height="235" rx="6" class="box-accent"/>
  <text x="227" y="166" text-anchor="middle" class="mono-blue">1. ВОРОНКА ОТБОРА</text>
  <rect x="85" y="186" width="285" height="40" class="box"/>
  <text x="227" y="211" text-anchor="middle" class="mono-bold">HR-скрининг → Техсекция</text>
  <line x1="227" y1="226" x2="227" y2="246" class="line-blue" marker-end="url(#arrowBlue)"/>
  <rect x="85" y="248" width="285" height="40" class="box-dark"/>
  <text x="227" y="273" text-anchor="middle" class="mono-bold">Лайвкодинг / System Design</text>
  <line x1="227" y1="288" x2="227" y2="308" class="line-orange" marker-end="url(#arrowOrange)"/>
  <rect x="85" y="310" width="285" height="40" class="box-warm"/>
  <text x="227" y="335" text-anchor="middle" class="mono-orange">Bar-Raiser / Оффер</text>

  <rect x="430" y="135" width="340" height="235" rx="6" class="box"/>
  <text x="600" y="166" text-anchor="middle" class="mono-blue">2. ФОРМУЛА ОТВЕТА</text>
  <rect x="455" y="188" width="290" height="68" class="box-accent"/>
  <text x="600" y="215" text-anchor="middle" class="mono-blue">Short Answer (30–60 сек)</text>
  <text x="600" y="237" text-anchor="middle" class="label">Суть + инвариант + цена решения</text>
  <line x1="600" y1="256" x2="600" y2="278" class="line-blue" marker-end="url(#arrowBlue)"/>
  <rect x="455" y="280" width="290" height="68" class="box-dark"/>
  <text x="600" y="307" text-anchor="middle" class="mono-bold">Точка контроля → Deep Dive</text>
  <text x="600" y="329" text-anchor="middle" class="label">Высокая плотность сигнала</text>

  <rect x="805" y="135" width="335" height="235" rx="6" class="box-warm"/>
  <text x="972" y="166" text-anchor="middle" class="mono-orange">3. РУБРИКИ ОЦЕНКИ</text>
  <rect x="830" y="188" width="285" height="44" class="box-accent"/>
  <text x="972" y="215" text-anchor="middle" class="mono-blue">Strong Hire · Проактивный анализ</text>
  <rect x="830" y="244" width="285" height="44" class="box"/>
  <text x="972" y="271" text-anchor="middle" class="mono-bold">Hire · Уверенная база грейда</text>
  <rect x="830" y="300" width="285" height="44" class="box-dark"/>
  <text x="972" y="327" text-anchor="middle" class="mono-orange">No Hire · Блеф и слепые гонки</text>

  <rect x="60" y="395" width="1080" height="165" rx="6" class="box"/>
  <text x="600" y="426" text-anchor="middle" class="mono-bold">МАТРИЦА ГРЕЙДОВ: МАСШТАБ ПОСЛЕДСТВИЙ И АВТОНОМИИ</text>
  <rect x="85" y="448" width="240" height="84" class="box-dark"/>
  <text x="205" y="476" text-anchor="middle" class="mono-bold">Junior</text>
  <text x="205" y="500" text-anchor="middle" class="label">Синтаксис, база stdlib, HTTP, SQL</text>
  <line x1="325" y1="490" x2="352" y2="490" class="line" marker-end="url(#arrow)"/>
  <rect x="355" y="448" width="240" height="84" class="box-accent"/>
  <text x="475" y="476" text-anchor="middle" class="mono-blue">Middle</text>
  <text x="475" y="500" text-anchor="middle" class="label">Типы, память, БД, брокеры</text>
  <line x1="595" y1="490" x2="622" y2="490" class="line-blue" marker-end="url(#arrowBlue)"/>
  <rect x="625" y="448" width="240" height="84" class="box-warm"/>
  <text x="745" y="476" text-anchor="middle" class="mono-orange">Senior</text>
  <text x="745" y="500" text-anchor="middle" class="label">GMP, GC, pprof, System Design</text>
  <line x1="865" y1="490" x2="892" y2="490" class="line-orange" marker-end="url(#arrowOrange)"/>
  <rect x="895" y="448" width="220" height="84" class="box"/>
  <text x="1005" y="476" text-anchor="middle" class="mono-bold">Staff</text>
  <text x="1005" y="500" text-anchor="middle" class="label">1M RPS, Zero-GC, FinOps, TLA+</text>
''',
    },
    {
        "dir": "sources/2. Junior — Язык Go, типы данных, ошибки и базовая стандартная библиотека",
        "filename": "cover-module-02-junior-go.svg",
        "code": "MOD 02",
        "title": "JUNIOR: ЯЗЫК GO, ТИПЫ, ОШИБКИ И STDLIB",
        "subtitle": "14 карточек: go build, UTF-8/rune, слайсы и мапы, интерфейсы, typed nil, %w и panic/recover",
        "caption": "Инженерная карта Модуля 2: фундаментальные типы Go, семантика значений, интерфейсы и обработка ошибок",
        "alt": "Инженерный чертёж Модуля 2: заголовок слайса, интерфейс (type, data), цепочка ошибок %w и defer/recover",
        "body": '''
  <rect x="60" y="135" width="335" height="235" rx="6" class="box-accent"/>
  <text x="227" y="166" text-anchor="middle" class="mono-blue">1. СЛАЙСЫ И СТРОКИ</text>
  <rect x="85" y="188" width="285" height="68" class="box"/>
  <text x="227" y="214" text-anchor="middle" class="mono-bold">SliceHeader {ptr, len, cap}</text>
  <text x="227" y="236" text-anchor="middle" class="label">nil slice vs []T{} в JSON</text>
  <rect x="85" y="274" width="285" height="72" class="box-dark"/>
  <text x="227" y="302" text-anchor="middle" class="mono-bold">string (immutable) · rune</text>
  <text x="227" y="324" text-anchor="middle" class="label">len(s) байты vs RuneCountInString</text>

  <rect x="430" y="135" width="340" height="235" rx="6" class="box"/>
  <text x="600" y="166" text-anchor="middle" class="mono-blue">2. ИНТЕРФЕЙСЫ И TYPED NIL</text>
  <rect x="455" y="188" width="290" height="68" class="box-warm"/>
  <text x="600" y="214" text-anchor="middle" class="mono-orange">Пара (type != nil, val == nil)</text>
  <text x="600" y="236" text-anchor="middle" class="label">Почему err != nil оказывается true</text>
  <rect x="455" y="274" width="290" height="72" class="box-accent"/>
  <text x="600" y="302" text-anchor="middle" class="mono-blue">Неявная реализация</text>
  <text x="600" y="324" text-anchor="middle" class="label">Композиция и comma-ok assertion</text>

  <rect x="805" y="135" width="335" height="235" rx="6" class="box"/>
  <text x="972" y="166" text-anchor="middle" class="mono-orange">3. ОШИБКИ И DEFER</text>
  <rect x="830" y="188" width="285" height="68" class="box-dark"/>
  <text x="972" y="214" text-anchor="middle" class="mono-bold">%w + errors.Is / errors.As</text>
  <text x="972" y="236" text-anchor="middle" class="label">Цепочки без потери контекста</text>
  <rect x="830" y="274" width="285" height="72" class="box-warm"/>
  <text x="972" y="302" text-anchor="middle" class="mono-orange">defer LIFO + *PanicNilError</text>
  <text x="972" y="324" text-anchor="middle" class="label">Захват аргументов в момент defer</text>

  <rect x="60" y="395" width="1080" height="165" rx="6" class="box-dark"/>
  <text x="600" y="426" text-anchor="middle" class="mono-bold">БАЗОВЫЕ ПРАКТИКИ STDLIB И ТИПИЗАЦИИ</text>
  <rect x="90" y="448" width="315" height="84" class="box"/>
  <text x="247" y="478" text-anchor="middle" class="mono-bold">var vs := · make vs new</text>
  <text x="247" y="502" text-anchor="middle" class="label">Zero values и Go 1.26 new(expr)</text>
  <rect x="440" y="448" width="320" height="84" class="box-accent"/>
  <text x="600" y="478" text-anchor="middle" class="mono-blue">map[comparable]V и struct</text>
  <text x="600" y="502" text-anchor="middle" class="label">Случайный порядок обхода мап</text>
  <rect x="795" y="448" width="315" height="84" class="box"/>
  <text x="952" y="478" text-anchor="middle" class="mono-bold">io · strings.Builder · slog</text>
  <text x="952" y="502" text-anchor="middle" class="label">os.Root против path traversal</text>
''',
    },
    {
        "dir": "sources/3. Junior — Базовая конкурентность, HTTP, SQL и основы Linux",
        "filename": "cover-module-03-junior-backend.svg",
        "code": "MOD 03",
        "title": "JUNIOR: КОНКУРЕНТНОСТЬ, HTTP, SQL И LINUX",
        "subtitle": "10 карточек: горутины, go test -race, Mutex/WaitGroup, каналы, context, ServeMux, SQL и TLS",
        "caption": "Инженерная карта Модуля 3: конкурентность на базе горутин и каналов, HTTP-сервер, database/sql и Linux",
        "alt": "Инженерный чертёж Модуля 3: горутины и -race, аксиомы каналов, ServeMux 1.22+ и жизненный цикл database/sql",
        "body": '''
  <rect x="60" y="135" width="335" height="235" rx="6" class="box-accent"/>
  <text x="227" y="166" text-anchor="middle" class="mono-blue">1. ГОРУТИНЫ И КАНАЛЫ</text>
  <rect x="85" y="188" width="285" height="68" class="box"/>
  <text x="227" y="214" text-anchor="middle" class="mono-bold">Стек 2 КБ vs 1–8 МБ потока ОС</text>
  <text x="227" y="236" text-anchor="middle" class="label">Конкурентность != Параллелизм</text>
  <rect x="85" y="274" width="285" height="72" class="box-warm"/>
  <text x="227" y="302" text-anchor="middle" class="mono-orange">Закрытый / nil канал</text>
  <text x="227" y="324" text-anchor="middle" class="label">Запись в закрытый → panic</text>

  <rect x="430" y="135" width="340" height="235" rx="6" class="box"/>
  <text x="600" y="166" text-anchor="middle" class="mono-blue">2. СИНХРОНИЗАЦИЯ И CONTEXT</text>
  <rect x="455" y="188" width="290" height="68" class="box-dark"/>
  <text x="600" y="214" text-anchor="middle" class="mono-bold">Mutex · RWMutex · WaitGroup · Once</text>
  <text x="600" y="236" text-anchor="middle" class="label">Детектор гонок go test -race</text>
  <rect x="455" y="274" width="290" height="72" class="box-accent"/>
  <text x="600" y="302" text-anchor="middle" class="mono-blue">select + context.WithTimeout</text>
  <text x="600" y="324" text-anchor="middle" class="label">Каскадная отмена дерева задач</text>

  <rect x="805" y="135" width="335" height="235" rx="6" class="box"/>
  <text x="972" y="166" text-anchor="middle" class="mono-orange">3. HTTP, SQL И LINUX</text>
  <rect x="830" y="188" width="285" height="68" class="box"/>
  <text x="972" y="214" text-anchor="middle" class="mono-bold">ServeMux "GET /orders/{id}"</text>
  <text x="972" y="236" text-anchor="middle" class="label">DNS → TCP → TLS → HTTP</text>
  <rect x="830" y="274" width="285" height="72" class="box-dark"/>
  <text x="972" y="302" text-anchor="middle" class="mono-bold">database/sql + ACID + B-Tree</text>
  <text x="972" y="324" text-anchor="middle" class="label">QueryRow держит conn до Scan()</text>

  <rect x="60" y="395" width="1080" height="165" rx="6" class="box"/>
  <text x="600" y="426" text-anchor="middle" class="mono-bold">БАЗОВЫЙ КОНТУР БЕЗОПАСНОСТИ И ОС</text>
  <rect x="90" y="448" width="315" height="84" class="box-dark"/>
  <text x="247" y="478" text-anchor="middle" class="mono-bold">Параметризованный SQL</text>
  <text x="247" y="502" text-anchor="middle" class="label">Защита от SQL-инъекций ($1, $2)</text>
  <rect x="440" y="448" width="320" height="84" class="box-accent"/>
  <text x="600" y="478" text-anchor="middle" class="mono-blue">Процессы, потоки, FD</text>
  <text x="600" y="502" text-anchor="middle" class="label">ulimit и закрытие дескрипторов</text>
  <rect x="795" y="448" width="315" height="84" class="box-warm"/>
  <text x="952" y="478" text-anchor="middle" class="mono-orange">bcrypt / Argon2id + TLS</text>
  <text x="952" y="502" text-anchor="middle" class="label">Соль и стойкое хеширование</text>
''',
    },
    {
        "dir": "sources/4. Middle — Внутреннее устройство типов, память и конкурентные паттерны",
        "filename": "cover-module-04-middle-internals.svg",
        "code": "MOD 04",
        "title": "MIDDLE: ВНУТРЕННОСТИ ТИПОВ И ПАМЯТЬ",
        "subtitle": "13 карточек: Swiss Tables, iface/eface, escape analysis, выравнивание, hchan, break Loop и паттерны",
        "caption": "Инженерная карта Модуля 4: представление типов в памяти, анализ побега и промышленные паттерны конкурентности",
        "alt": "Инженерный чертёж Модуля 4: рост cap (Go 1.18+), Swiss Tables (1.24+), hchan, утечки и singleflight",
        "body": '''
  <rect x="60" y="135" width="335" height="235" rx="6" class="box-accent"/>
  <text x="227" y="166" text-anchor="middle" class="mono-blue">1. ТИПЫ ПОД КАПОТОМ</text>
  <rect x="85" y="188" width="285" height="68" class="box"/>
  <text x="227" y="214" text-anchor="middle" class="mono-bold">Swiss Tables (1.24+) vs hmap</text>
  <text x="227" y="236" text-anchor="middle" class="label">delete ставит tombstone, без сдвига</text>
  <rect x="85" y="274" width="285" height="72" class="box-dark"/>
  <text x="227" y="302" text-anchor="middle" class="mono-bold">iface / eface · unsafe.Slice</text>
  <text x="227" y="324" text-anchor="middle" class="label">Full slice expr a[i:j:k] и Go 1.18 cap</text>

  <rect x="430" y="135" width="340" height="235" rx="6" class="box"/>
  <text x="600" y="166" text-anchor="middle" class="mono-blue">2. СТЕК, КУЧА И ВЫРАВНИВАНИЕ</text>
  <rect x="455" y="188" width="290" height="68" class="box-warm"/>
  <text x="600" y="214" text-anchor="middle" class="mono-orange">Escape Analysis (-gcflags=-m)</text>
  <text x="600" y="236" text-anchor="middle" class="label">Интерфейсы, замыкания, возврат *T</text>
  <rect x="455" y="274" width="290" height="72" class="box-accent"/>
  <text x="600" y="302" text-anchor="middle" class="mono-blue">Padding + Cache Line (64B)</text>
  <text x="600" y="324" text-anchor="middle" class="label">Ложное разделение (false sharing)</text>

  <rect x="805" y="135" width="335" height="235" rx="6" class="box"/>
  <text x="972" y="166" text-anchor="middle" class="mono-orange">3. HCHAN И ЛОВУШКИ SELECT</text>
  <rect x="830" y="188" width="285" height="68" class="box-dark"/>
  <text x="972" y="214" text-anchor="middle" class="mono-bold">buf + sendq / recvq (sudog)</text>
  <text x="972" y="236" text-anchor="middle" class="label">Метка break Loop при дренаже</text>
  <rect x="830" y="274" width="285" height="72" class="box-warm"/>
  <text x="972" y="302" text-anchor="middle" class="mono-orange">Таймеры Go 1.23+ (GC + cap=0)</text>
  <text x="972" y="324" text-anchor="middle" class="label">Без устаревших тиков при Reset</text>

  <rect x="60" y="395" width="1080" height="165" rx="6" class="box-dark"/>
  <text x="600" y="426" text-anchor="middle" class="mono-bold">ИНСТРУМЕНТЫ КООРДИНАЦИИ И ПРОВЕРКИ</text>
  <rect x="90" y="448" width="315" height="84" class="box"/>
  <text x="247" y="478" text-anchor="middle" class="mono-bold">sync.Pool · sync.Map</text>
  <text x="247" y="502" text-anchor="middle" class="label">Переиспользование между циклами GC</text>
  <rect x="440" y="448" width="320" height="84" class="box-accent"/>
  <text x="600" y="478" text-anchor="middle" class="mono-blue">errgroup · singleflight (WaitGroup)</text>
  <text x="600" y="502" text-anchor="middle" class="label">Схлопывание дублей запросов к БД</text>
  <rect x="795" y="448" width="315" height="84" class="box"/>
  <text x="952" y="478" text-anchor="middle" class="mono-bold">Pipeline · Fan-In · Fuzzing</text>
  <text x="952" y="502" text-anchor="middle" class="label">httptest и go test -fuzz</text>
''',
    },
    {
        "dir": "sources/5. Middle — Промышленный бэкенд, базы данных, брокеры и безопасность",
        "filename": "cover-module-05-middle-backend.svg",
        "code": "MOD 05",
        "title": "MIDDLE: БЭКЕНД, БАЗЫ ДАННЫХ И БРОКЕРЫ",
        "subtitle": "13 карточек: http.Transport, gRPC/HTTP3, MVCC/WAL, EXPLAIN, Kafka/RabbitMQ/Outbox, OAuth2 и AppSec",
        "caption": "Инженерная карта Модуля 5: сетевой транспорт, PostgreSQL под капотом, очереди сообщений и безопасность API",
        "alt": "Инженерный чертёж Модуля 5: Keep-Alive, изоляция MVCC, партиции Kafka, Transactional Outbox и OAuth2/mTLS",
        "body": '''
  <rect x="60" y="135" width="335" height="235" rx="6" class="box-accent"/>
  <text x="227" y="166" text-anchor="middle" class="mono-blue">1. ТРАНСПОРТ И ПРОТОКОЛЫ</text>
  <rect x="85" y="188" width="285" height="68" class="box"/>
  <text x="227" y="214" text-anchor="middle" class="mono-bold">http.Transport · Keep-Alive</text>
  <text x="227" y="236" text-anchor="middle" class="label">MaxIdleConnsPerHost против утечек</text>
  <rect x="85" y="274" width="285" height="72" class="box-dark"/>
  <text x="227" y="302" text-anchor="middle" class="mono-bold">HTTP/2 · HTTP/3 · gRPC · SSE</text>
  <text x="227" y="324" text-anchor="middle" class="label">Graceful Shutdown без обрыва запросов</text>

  <rect x="430" y="135" width="340" height="235" rx="6" class="box"/>
  <text x="600" y="166" text-anchor="middle" class="mono-blue">2. POSTGRESQL И ИНДЕКСЫ</text>
  <rect x="455" y="188" width="290" height="68" class="box-warm"/>
  <text x="600" y="214" text-anchor="middle" class="mono-orange">MVCC · WAL · VACUUM · InnoDB</text>
  <text x="600" y="236" text-anchor="middle" class="label">Аномалии от Dirty Read до Write Skew</text>
  <rect x="455" y="274" width="290" height="72" class="box-accent"/>
  <text x="600" y="302" text-anchor="middle" class="mono-blue">B-Tree · GIN · BRIN · EXPLAIN</text>
  <text x="600" y="324" text-anchor="middle" class="label">SKIP LOCKED, пулы pgx, шардирование</text>

  <rect x="805" y="135" width="335" height="235" rx="6" class="box"/>
  <text x="972" y="166" text-anchor="middle" class="mono-orange">3. БРОКЕРЫ И APPSEC</text>
  <rect x="830" y="188" width="285" height="68" class="box-dark"/>
  <text x="972" y="214" text-anchor="middle" class="mono-bold">Kafka · RabbitMQ · NATS</text>
  <text x="972" y="236" text-anchor="middle" class="label">Consumer Groups и Outbox/Inbox</text>
  <rect x="830" y="274" width="285" height="72" class="box-warm"/>
  <text x="972" y="302" text-anchor="middle" class="mono-orange">OAuth2 · JWT · mTLS · RE2</text>
  <text x="972" y="324" text-anchor="middle" class="label">CrossOriginProtection и иммунитет ReDoS</text>

  <rect x="60" y="395" width="1080" height="165" rx="6" class="box"/>
  <text x="600" y="426" text-anchor="middle" class="mono-bold">СКВОЗНОЙ ПОТОК НАДЁЖНОЙ ЗАПИСИ: БД + БРОКЕР</text>
  <rect x="95" y="452" width="260" height="76" class="box-accent"/>
  <text x="225" y="484" text-anchor="middle" class="mono-blue">BEGIN TX в PostgreSQL</text>
  <text x="225" y="508" text-anchor="middle" class="label">Заказ + таблица outbox</text>
  <line x1="355" y1="490" x2="455" y2="490" class="line-blue" marker-end="url(#arrowBlue)"/>
  <rect x="460" y="452" width="280" height="76" class="box-dark"/>
  <text x="600" y="484" text-anchor="middle" class="mono-bold">Relay / Debezium CDC</text>
  <text x="600" y="508" text-anchor="middle" class="label">Публикация At-Least-Once в Kafka</text>
  <line x1="740" y1="490" x2="840" y2="490" class="line-orange" marker-end="url(#arrowOrange)"/>
  <rect x="845" y="452" width="260" height="76" class="box-warm"/>
  <text x="975" y="484" text-anchor="middle" class="mono-orange">Consumer + Inbox</text>
  <text x="975" y="508" text-anchor="middle" class="label">Идемпотентная дедупликация</text>
''',
    },
    {
        "dir": "sources/6. Senior — Go Runtime, планировщик GMP, GC и модель памяти",
        "filename": "cover-module-06-senior-runtime.svg",
        "code": "MOD 06",
        "title": "SENIOR: GO RUNTIME, GMP, GC И LINUX",
        "subtitle": "13 карточек: sysmon/netpoller, GMP и вытеснение, аллокатор, Tri-Color GC, happens-before, pprof и epoll",
        "caption": "Инженерная карта Модуля 6: архитектура рантайма Go, модель памяти, профилирование и ядро Linux",
        "alt": "Инженерный чертёж Модуля 6: планировщик GMP, аллокатор mcache/mheap, Tri-color GC, atomic и epoll",
        "body": '''
  <rect x="60" y="135" width="335" height="235" rx="6" class="box-accent"/>
  <text x="227" y="166" text-anchor="middle" class="mono-blue">1. ПЛАНИРОВЩИК GMP</text>
  <rect x="85" y="188" width="285" height="68" class="box"/>
  <text x="227" y="214" text-anchor="middle" class="mono-bold">G · M · P (LRQ / GRQ / Steal)</text>
  <text x="227" y="236" text-anchor="middle" class="label">Handoff при блокирующем syscall/CGO</text>
  <rect x="85" y="274" width="285" height="72" class="box-dark"/>
  <text x="227" y="302" text-anchor="middle" class="mono-bold">sysmon + Async Preemption</text>
  <text x="227" y="324" text-anchor="middle" class="label">SIGURG и контейнерный GOMAXPROCS</text>

  <rect x="430" y="135" width="340" height="235" rx="6" class="box"/>
  <text x="600" y="166" text-anchor="middle" class="mono-blue">2. АЛЛОКАТОР И GC</text>
  <rect x="455" y="188" width="290" height="68" class="box-dark"/>
  <text x="600" y="214" text-anchor="middle" class="mono-bold">mcache → mcentral → mheap</text>
  <text x="600" y="236" text-anchor="middle" class="label">67 классов размеров + noscan-спаны</text>
  <rect x="455" y="274" width="290" height="72" class="box-warm"/>
  <text x="600" y="302" text-anchor="middle" class="mono-orange">Tri-color + Hybrid Barrier</text>
  <text x="600" y="324" text-anchor="middle" class="label">GOGC · GOMEMLIMIT · Green Tea GC</text>

  <rect x="805" y="135" width="335" height="235" rx="6" class="box"/>
  <text x="972" y="166" text-anchor="middle" class="mono-orange">3. MEMORY MODEL И LINUX</text>
  <rect x="830" y="188" width="285" height="68" class="box-accent"/>
  <text x="972" y="214" text-anchor="middle" class="mono-blue">happens-before · sync/atomic</text>
  <text x="972" y="236" text-anchor="middle" class="label">Почему в Go с GC нет наивной ABA</text>
  <rect x="830" y="274" width="285" height="72" class="box"/>
  <text x="972" y="302" text-anchor="middle" class="mono-bold">epoll ET · vfork/clone · cgroups</text>
  <text x="972" y="324" text-anchor="middle" class="label">Netpoller и системные вызовы ОС</text>

  <rect x="60" y="395" width="1080" height="165" rx="6" class="box-dark"/>
  <text x="600" y="426" text-anchor="middle" class="mono-bold">ДИАГНОСТИКА И ПРИБОРЫ ПРОИЗВОДИТЕЛЬНОСТИ</text>
  <rect x="90" y="448" width="315" height="84" class="box"/>
  <text x="247" y="478" text-anchor="middle" class="mono-bold">pprof (CPU / heap / mutex)</text>
  <text x="247" y="502" text-anchor="middle" class="label">Выборка стеков без остановки кода</text>
  <rect x="440" y="448" width="320" height="84" class="box-accent"/>
  <text x="600" y="478" text-anchor="middle" class="mono-blue">go tool trace + b.Loop()</text>
  <text x="600" y="502" text-anchor="middle" class="label">Хронология горутин и benchstat</text>
  <rect x="795" y="448" width="315" height="84" class="box-warm"/>
  <text x="952" y="478" text-anchor="middle" class="mono-orange">Delve · GODEBUG · metrics</text>
  <text x="952" y="502" text-anchor="middle" class="label">Core dumps и runtime/metrics</text>
''',
    },
    {
        "dir": "sources/7. Senior — System Design, распределённые системы и Highload",
        "filename": "cover-module-07-senior-sysdesign.svg",
        "code": "MOD 07",
        "title": "SENIOR: SYSTEM DESIGN И HIGHLOAD",
        "subtitle": "12 карточек: FR/NFR, кэши, Raft/PACELC, fencing tokens, Saga vs 2PC и кейсы FinTech / Matching Engine",
        "caption": "Инженерная карта Модуля 7: методика проектирования распределённых систем и высоконагруженные кейсы",
        "alt": "Инженерный чертёж Модуля 7: балансировка, кэширование, Raft и fencing tokens, Saga и платёжный шлюз",
        "body": '''
  <rect x="60" y="135" width="335" height="235" rx="6" class="box-accent"/>
  <text x="227" y="166" text-anchor="middle" class="mono-blue">1. ТРАФИК И КЭШИ</text>
  <rect x="85" y="188" width="285" height="68" class="box"/>
  <text x="227" y="214" text-anchor="middle" class="mono-bold">FR/NFR · SLA/SLO · Capacity</text>
  <text x="227" y="236" text-anchor="middle" class="label">L4/L7 балансировка и Service Discovery</text>
  <rect x="85" y="274" width="285" height="72" class="box-dark"/>
  <text x="227" y="302" text-anchor="middle" class="mono-bold">CDN · Stampede · Penetration</text>
  <text x="227" y="324" text-anchor="middle" class="label">Singleflight + Bloom filter + TTL jitter</text>

  <rect x="430" y="135" width="340" height="235" rx="6" class="box"/>
  <text x="600" y="166" text-anchor="middle" class="mono-blue">2. КОНСЕНСУС И УСТОЙЧИВОСТЬ</text>
  <rect x="455" y="188" width="290" height="68" class="box-warm"/>
  <text x="600" y="214" text-anchor="middle" class="mono-orange">CAP / PACELC · Кворумы · Raft</text>
  <text x="600" y="236" text-anchor="middle" class="label">Fencing tokens против пауз GC</text>
  <rect x="455" y="274" width="290" height="72" class="box-accent"/>
  <text x="600" y="302" text-anchor="middle" class="mono-blue">Breaker · Retry+Jitter · Bulkhead</text>
  <text x="600" y="324" text-anchor="middle" class="label">Load Shedding и управление деградацией</text>

  <rect x="805" y="135" width="335" height="235" rx="6" class="box"/>
  <text x="972" y="166" text-anchor="middle" class="mono-orange">3. РАСПРЕДЕЛЁННЫЕ СДЕЛКИ</text>
  <rect x="830" y="188" width="285" height="68" class="box-dark"/>
  <text x="972" y="214" text-anchor="middle" class="mono-bold">Saga (Оркестрация) vs 2PC</text>
  <text x="972" y="236" text-anchor="middle" class="label">Компенсации и Eventual Consistency</text>
  <rect x="830" y="274" width="285" height="72" class="box"/>
  <text x="972" y="302" text-anchor="middle" class="mono-bold">Rate Limiter + Idempotency</text>
  <text x="972" y="324" text-anchor="middle" class="label">Redis Lua-скрипты и локальные бакеты</text>

  <rect x="60" y="395" width="1080" height="165" rx="6" class="box-dark"/>
  <text x="600" y="426" text-anchor="middle" class="mono-bold">ТРИ ЭТАЛОННЫХ ПРОДАКШЕН-КЕЙСА ДЛЯ ИНТЕРВЬЮ</text>
  <rect x="90" y="448" width="315" height="84" class="box-accent"/>
  <text x="247" y="478" text-anchor="middle" class="mono-blue">FinTech: Платёжный шлюз</text>
  <text x="247" y="502" text-anchor="middle" class="label">Двойная запись и защита от double spend</text>
  <rect x="440" y="448" width="320" height="84" class="box-warm"/>
  <text x="600" y="478" text-anchor="middle" class="mono-orange">Highload: Matching Engine</text>
  <text x="600" y="502" text-anchor="middle" class="label">Single-writer, стакан заявок, LMAX</text>
  <rect x="795" y="448" width="315" height="84" class="box"/>
  <text x="952" y="478" text-anchor="middle" class="mono-bold">Data: Аналитика и Антифрод</text>
  <text x="952" y="502" text-anchor="middle" class="label">Kafka → скользящие окна → ClickHouse</text>
''',
    },
    {
        "dir": "sources/8. Эволюция Go 1.24–1.27 на собеседованиях",
        "filename": "cover-module-08-go-evolution.svg",
        "code": "MOD 08",
        "title": "ЭВОЛЮЦИЯ GO 1.24–1.27 НА СОБЕСЕДОВАНИЯХ",
        "subtitle": "8 карточек: iter/unique, Swiss Tables/weak/AddCleanup, synctest, FlightRecorder, Green Tea GC и Go 1.27 stdlib",
        "caption": "Инженерная карта Модуля 8: хронология ключевых возможностей языка, рантайма и stdlib от Go 1.23 до Go 1.27",
        "alt": "Инженерный чертёж Модуля 8: возможности Go 1.24, 1.25, 1.26 и 1.27 для технических интервью",
        "body": '''
  <rect x="55" y="135" width="255" height="260" rx="6" class="box"/>
  <text x="182" y="166" text-anchor="middle" class="mono-bold">GO 1.23–1.24</text>
  <rect x="75" y="188" width="215" height="44" class="box-dark"/>
  <text x="182" y="215" text-anchor="middle" class="mono">iter.Seq · iter.Pull · unique</text>
  <rect x="75" y="242" width="215" height="44" class="box-accent"/>
  <text x="182" y="269" text-anchor="middle" class="mono-blue">Swiss Tables · weak.Pointer</text>
  <rect x="75" y="296" width="215" height="44" class="box"/>
  <text x="182" y="323" text-anchor="middle" class="mono">AddCleanup · os.Root</text>
  <rect x="75" y="348" width="215" height="32" class="box-dark"/>
  <text x="182" y="369" text-anchor="middle" class="label">omitzero · b.Loop()</text>

  <line x1="310" y1="265" x2="335" y2="265" class="line-blue" marker-end="url(#arrowBlue)"/>

  <rect x="340" y="135" width="255" height="260" rx="6" class="box-accent"/>
  <text x="467" y="166" text-anchor="middle" class="mono-blue">GO 1.25</text>
  <rect x="360" y="188" width="215" height="44" class="box"/>
  <text x="467" y="215" text-anchor="middle" class="mono-bold">testing/synctest (пузырь)</text>
  <rect x="360" y="242" width="215" height="44" class="box-dark"/>
  <text x="467" y="269" text-anchor="middle" class="mono">Container GOMAXPROCS</text>
  <rect x="360" y="296" width="215" height="44" class="box"/>
  <text x="467" y="323" text-anchor="middle" class="mono">FlightRecorder · wg.Go</text>
  <rect x="360" y="348" width="215" height="32" class="box-warm"/>
  <text x="467" y="369" text-anchor="middle" class="label">CrossOriginProtection</text>

  <line x1="595" y1="265" x2="620" y2="265" class="line-blue" marker-end="url(#arrowBlue)"/>

  <rect x="625" y="135" width="255" height="260" rx="6" class="box"/>
  <text x="752" y="166" text-anchor="middle" class="mono-bold">GO 1.26</text>
  <rect x="645" y="188" width="215" height="44" class="box-accent"/>
  <text x="752" y="215" text-anchor="middle" class="mono-blue">Green Tea GC (по умолч.)</text>
  <rect x="645" y="242" width="215" height="44" class="box"/>
  <text x="752" y="269" text-anchor="middle" class="mono-bold">new(expr) · errors.AsType</text>
  <rect x="645" y="296" width="215" height="44" class="box-dark"/>
  <text x="752" y="323" text-anchor="middle" class="mono">slog.MultiHandler · Peek</text>
  <rect x="645" y="348" width="215" height="32" class="box"/>
  <text x="752" y="369" text-anchor="middle" class="label">crypto/hpke · ArtifactDir</text>

  <line x1="880" y1="265" x2="905" y2="265" class="line-orange" marker-end="url(#arrowOrange)"/>

  <rect x="910" y="135" width="235" height="260" rx="6" class="box-warm"/>
  <text x="1027" y="166" text-anchor="middle" class="mono-orange">GO 1.27</text>
  <rect x="928" y="188" width="199" height="44" class="box"/>
  <text x="1027" y="215" text-anchor="middle" class="mono-bold">encoding/json/v2</text>
  <rect x="928" y="242" width="199" height="44" class="box-accent"/>
  <text x="1027" y="269" text-anchor="middle" class="mono-blue">uuid (V4/V7) · CutLast</text>
  <rect x="928" y="296" width="199" height="44" class="box-dark"/>
  <text x="1027" y="323" text-anchor="middle" class="mono">goroutineleak · malloc</text>
  <rect x="928" y="348" width="199" height="32" class="box"/>
  <text x="1027" y="369" text-anchor="middle" class="label">Generic Methods · mldsa</text>

  <rect x="55" y="420" width="1090" height="140" rx="6" class="box-dark"/>
  <text x="600" y="452" text-anchor="middle" class="mono-bold">ЧТО БОЛЬШЕ ВСЕГО ЦЕНЯТ НА ИНТЕРВЬЮ ПО НОВЫМ ВЕРСИЯМ</text>
  <text x="600" y="484" text-anchor="middle" class="sub">1. Умение убрать flaky-тесты через testing/synctest вместо time.Sleep</text>
  <text x="600" y="510" text-anchor="middle" class="sub">2. Понимание, почему Green Tea GC + noscan-структуры снижают простои кэша CPU</text>
  <text x="600" y="536" text-anchor="middle" class="sub">3. Знание точных контрактов Go 1.27 (json/v2, uuid.NewV7, RowsColumnScanner, FlightRecorder)</text>
''',
    },
    {
        "dir": "sources/9. Практикум лайвкодинга — типовые задачи на Go",
        "filename": "cover-module-09-livecoding.svg",
        "code": "MOD 09",
        "title": "ПРАКТИКУМ ЛАЙВКОДИНГА НА GO 1.27",
        "subtitle": "10 задач: Worker Pool, Rate Limiter, LRU/weak, Pub/Sub, Consistent Hash, MapReduce, Retry, Singleflight, CSV",
        "caption": "Инженерная карта Модуля 9: десять эталонных задач лайвкодинга, проверенных под go test -race",
        "alt": "Инженерный чертёж Модуля 9: задачи лайвкодинга на Go 1.27 с защитой граничных случаев и гонок",
        "body": '''
  <rect x="60" y="135" width="335" height="235" rx="6" class="box-accent"/>
  <text x="227" y="166" text-anchor="middle" class="mono-blue">1. ПОТОКИ И ОГРАНИЧЕНИЕ</text>
  <rect x="85" y="188" width="285" height="68" class="box"/>
  <text x="227" y="214" text-anchor="middle" class="mono-bold">Worker Pool + Graceful Stop</text>
  <text x="227" y="236" text-anchor="middle" class="label">Единственный отправитель закрывает jobs</text>
  <rect x="85" y="274" width="285" height="72" class="box-dark"/>
  <text x="227" y="302" text-anchor="middle" class="mono-bold">Token Bucket + Sliding Window</text>
  <text x="227" y="324" text-anchor="middle" class="label">lastUpdate = time.Now() на старте</text>

  <rect x="430" y="135" width="340" height="235" rx="6" class="box"/>
  <text x="600" y="166" text-anchor="middle" class="mono-blue">2. КЭШИ, ШАРДЫ И БРОКЕР</text>
  <rect x="455" y="188" width="290" height="68" class="box-warm"/>
  <text x="600" y="214" text-anchor="middle" class="mono-orange">Generic LRU (cap &gt; 0) + weak</text>
  <text x="600" y="236" text-anchor="middle" class="label">Lock (не RLock) на MoveToFront</text>
  <rect x="455" y="274" width="290" height="72" class="box-accent"/>
  <text x="600" y="302" text-anchor="middle" class="mono-blue">Pub/Sub + Consistent Hash</text>
  <text x="600" y="324" text-anchor="middle" class="label">Защита от гонки отписки и пустого кольца</text>

  <rect x="805" y="135" width="335" height="235" rx="6" class="box"/>
  <text x="972" y="166" text-anchor="middle" class="mono-orange">3. УСТОЙЧИВОСТЬ И РЕВЬЮ</text>
  <rect x="830" y="188" width="285" height="68" class="box-dark"/>
  <text x="972" y="214" text-anchor="middle" class="mono-bold">Retry+Jitter · Circuit Breaker</text>
  <text x="972" y="236" text-anchor="middle" class="label">Singleflight (WaitGroup) + TTL-кэш</text>
  <rect x="830" y="274" width="285" height="72" class="box-warm"/>
  <text x="972" y="302" text-anchor="middle" class="mono-orange">MapReduce · Потоковый CSV</text>
  <text x="972" y="324" text-anchor="middle" class="label">len &lt; NumCPU и ловушка ReuseRecord</text>

  <rect x="60" y="395" width="1080" height="165" rx="6" class="box-dark"/>
  <text x="600" y="426" text-anchor="middle" class="mono-bold">ЧЕКЛИСТ СДАЧИ ЗАДАЧИ НА ЛАЙВКОДИНГЕ</text>
  <rect x="85" y="450" width="245" height="80" class="box"/>
  <text x="207" y="482" text-anchor="middle" class="mono-bold">1. Граничные входы</text>
  <text x="207" y="506" text-anchor="middle" class="label">nil, len == 0, cap &lt;= 0</text>
  <rect x="348" y="450" width="245" height="80" class="box-accent"/>
  <text x="470" y="482" text-anchor="middle" class="mono-blue">2. Отмена и закрытие</text>
  <text x="470" y="506" text-anchor="middle" class="label">ctx.Done() в каждом select</text>
  <rect x="610" y="450" width="245" height="80" class="box-warm"/>
  <text x="732" y="482" text-anchor="middle" class="mono-orange">3. Гонки данных</text>
  <text x="732" y="506" text-anchor="middle" class="label">go test -race -count=1</text>
  <rect x="872" y="450" width="243" height="80" class="box"/>
  <text x="993" y="482" text-anchor="middle" class="mono-bold">4. Нет утечек</text>
  <text x="993" y="506" text-anchor="middle" class="label">Ticker.Stop / Close / Wait</text>
''',
    },
    {
        "dir": "sources/10. Staff — Архитектурное лидерство, поведенческое интервью и финальный чеклист",
        "filename": "cover-module-10-staff-leadership.svg",
        "code": "MOD 10",
        "title": "STAFF: ЛИДЕРСТВО, STAR И ЧЕКЛИСТ",
        "subtitle": "10 карточек: 1M RPS и p99, Zero-GC, Prod Debug, FinOps/ROI, Zero-Downtime, TLA+, STAR и матрица готовности",
        "caption": "Инженерная карта Модуля 10: архитектура уровня Staff, поведенческое интервью STAR и финальная сверка",
        "alt": "Инженерный чертёж Модуля 10: 1M RPS, Zero-Downtime миграции, STAR-структура и чеклист перед интервью",
        "body": '''
  <rect x="60" y="135" width="335" height="235" rx="6" class="box-accent"/>
  <text x="227" y="166" text-anchor="middle" class="mono-blue">1. МАСШТАБ И НАДЁЖНОСТЬ</text>
  <rect x="85" y="188" width="285" height="68" class="box"/>
  <text x="227" y="214" text-anchor="middle" class="mono-bold">1M RPS · p99: 100мс → 10мс</text>
  <text x="227" y="236" text-anchor="middle" class="label">Zero-GC, hedged requests, batching</text>
  <rect x="85" y="274" width="285" height="72" class="box-dark"/>
  <text x="227" y="302" text-anchor="middle" class="mono-bold">Prod Debug · Zero-Downtime</text>
  <text x="227" y="324" text-anchor="middle" class="label">Expand-Contract, Canary, Multi-Region</text>

  <rect x="430" y="135" width="340" height="235" rx="6" class="box"/>
  <text x="600" y="166" text-anchor="middle" class="mono-blue">2. ЭКОНОМИКА И ФОРМАЛЬНОСТЬ</text>
  <rect x="455" y="188" width="290" height="68" class="box-warm"/>
  <text x="600" y="214" text-anchor="middle" class="mono-orange">Capacity Planning · FinOps · ROI</text>
  <text x="600" y="236" text-anchor="middle" class="label">TCO self-managed vs managed</text>
  <rect x="455" y="274" width="290" height="72" class="box-accent"/>
  <text x="600" y="302" text-anchor="middle" class="mono-blue">Self-Healing · TLA+ · Монолиты</text>
  <text x="600" y="324" text-anchor="middle" class="label">Защита от распределённого монолита</text>

  <rect x="805" y="135" width="335" height="235" rx="6" class="box"/>
  <text x="972" y="166" text-anchor="middle" class="mono-orange">3. ПОВЕДЕНИЕ И ЛИДЕРСТВО</text>
  <rect x="830" y="188" width="285" height="68" class="box-dark"/>
  <text x="972" y="214" text-anchor="middle" class="mono-bold">STAR: Situation → Result</text>
  <text x="972" y="236" text-anchor="middle" class="label">Конфликты, ошибки, личный вклад</text>
  <rect x="830" y="274" width="285" height="72" class="box-warm"/>
  <text x="972" y="302" text-anchor="middle" class="mono-orange">Blameless Postmortem · Mentoring</text>
  <text x="972" y="324" text-anchor="middle" class="label">Code Review и рост всей команды</text>

  <rect x="60" y="395" width="1080" height="165" rx="6" class="box"/>
  <text x="600" y="426" text-anchor="middle" class="mono-bold">ФИНАЛЬНАЯ СВЕРКА ГОТОВНОСТИ (7 ДНЕЙ ДО ОФФЕРА)</text>
  <rect x="95" y="452" width="290" height="76" class="box-accent"/>
  <text x="240" y="484" text-anchor="middle" class="mono-blue">Матрица Junior → Staff</text>
  <text x="240" y="508" text-anchor="middle" class="label">Закрыть красные пробелы теории</text>
  <rect x="455" y="452" width="290" height="76" class="box-dark"/>
  <text x="600" y="484" text-anchor="middle" class="mono-bold">2 мок-секции + 5 STAR</text>
  <text x="600" y="508" text-anchor="middle" class="label">Репетиция вслух с таймером</text>
  <rect x="815" y="452" width="290" height="76" class="box-warm"/>
  <text x="960" y="484" text-anchor="middle" class="mono-orange">Сильные вопросы команде</text>
  <text x="960" y="508" text-anchor="middle" class="label">Техдолг, онколл, метрики успеха</text>
''',
    },
]


def main() -> int:
    for item in COVERS:
        mod_dir = os.path.join(ROOT, item["dir"])
        if not os.path.isdir(mod_dir):
            print(f"SKIP (нет каталога пока): {item['dir']}")
            continue
        media_dir = os.path.join(mod_dir, "media")
        os.makedirs(media_dir, exist_ok=True)
        svg_path = os.path.join(media_dir, item["filename"])
        svg_text = HEADER + item["body"] + footer_block(item["code"], item["title"], item["subtitle"])
        ET.fromstring(svg_text.encode("utf-8"))
        with open(svg_path, "w", encoding="utf-8", newline="\n") as fp:
            fp.write(svg_text)

        credits_path = os.path.join(media_dir, "credits.toml")
        entry = {
            "caption": item["caption"],
            "alt": item["alt"],
            "author": "Серия go-textbook-v2",
            "license": "own",
            "invert_dark": True,
        }
        comments = [f"Инженерная обложка {item['code']} Тома 7"]
        write_credits(credits_path, item["filename"], credits_block(item["filename"], entry, comments))
        load_credits(credits_path)
        kb = os.path.getsize(svg_path) / 1024
        print(f"OK {item['code']} -> {os.path.relpath(svg_path, ROOT)} ({kb:.1f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
