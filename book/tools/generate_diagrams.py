#!/usr/bin/env python3
"""
book/tools/generate_diagrams.py
Генерация 26 точных технических SVG-схем Тома 7 в едином стиле инженерного чертежа
(1040×460, светлый фон #fcfaf5, тёмный контур #1e293b, акценты #0369a1 и #c2410c,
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


def wrap_svg(w: int, h: int, title: str, subtitle: str, body: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="#e2e8f0" stroke-width="0.7"/>
    </pattern>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#1e293b"/>
    </marker>
    <marker id="arrowBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#0369a1"/>
    </marker>
    <marker id="arrowOrange" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#c2410c"/>
    </marker>
  </defs>
  <style>
    .bg {{ fill: #fcfaf5; }}
    .frame {{ fill: none; stroke: #1e293b; stroke-width: 2; }}
    .box {{ fill: #ffffff; stroke: #1e293b; stroke-width: 1.8; }}
    .box-accent {{ fill: #f0f9ff; stroke: #0369a1; stroke-width: 2; }}
    .box-warm {{ fill: #fff7ed; stroke: #c2410c; stroke-width: 2; }}
    .box-dark {{ fill: #f1f5f9; stroke: #334155; stroke-width: 1.8; }}
    .line {{ fill: none; stroke: #1e293b; stroke-width: 2; }}
    .line-blue {{ fill: none; stroke: #0369a1; stroke-width: 2.2; }}
    .line-orange {{ fill: none; stroke: #c2410c; stroke-width: 2.2; }}
    .line-dash {{ fill: none; stroke: #64748b; stroke-width: 1.6; stroke-dasharray: 6 4; }}
    .h1 {{ font-family: "JetBrains Mono", "Fira Code", monospace; font-size: 18px; font-weight: 700; fill: #0f172a; }}
    .sub {{ font-family: "Inter", "IBM Plex Sans", sans-serif; font-size: 13px; fill: #334155; }}
    .mono {{ font-family: "JetBrains Mono", "Fira Code", monospace; font-size: 13px; fill: #0f172a; }}
    .mono-sm {{ font-family: "JetBrains Mono", "Fira Code", monospace; font-size: 11.5px; fill: #334155; }}
    .mono-bold {{ font-family: "JetBrains Mono", "Fira Code", monospace; font-size: 13.5px; font-weight: 700; fill: #0f172a; }}
    .mono-blue {{ font-family: "JetBrains Mono", "Fira Code", monospace; font-size: 13.5px; font-weight: 700; fill: #0369a1; }}
    .mono-orange {{ font-family: "JetBrains Mono", "Fira Code", monospace; font-size: 13.5px; font-weight: 700; fill: #c2410c; }}
    .label {{ font-family: "Inter", "IBM Plex Sans", sans-serif; font-size: 12.5px; fill: #475569; }}
  </style>
  <rect width="{w}" height="{h}" class="bg"/>
  <rect x="16" y="16" width="{w - 32}" height="{h - 32}" fill="url(#grid)"/>
  <rect x="16" y="16" width="{w - 32}" height="{h - 32}" class="frame"/>
  <rect x="16" y="16" width="{w - 32}" height="58" fill="#f8fafc" stroke="#1e293b" stroke-width="1.6"/>
  <rect x="16" y="16" width="8" height="58" fill="#0369a1"/>
  <text x="38" y="42" class="h1">{title}</text>
  <text x="38" y="63" class="sub">{subtitle}</text>
{body}
</svg>
'''


DIAGRAMS = [
    # --- МОДУЛЬ 1 (2 схемы) ---
    {
        "dir": "sources/1. Стратегия и анатомия технических собеседований",
        "filename": "interview-funnel-and-grades.svg",
        "w": 1040, "h": 460,
        "title": "ВОРОНКА НАЙМА И МАСШТАБ ПОСЛЕДСТВИЙ ПО ГРЕЙДАМ",
        "subtitle": "Почему на старших грейдах фокус смещается с синтаксиса на цену отказа и архитектуру",
        "caption": "Воронка этапов Go-интервью и рост цены архитектурного решения от Junior к Staff",
        "alt": "Схема воронки этапов собеседования и матрицы последствий Junior, Middle, Senior и Staff",
        "body": '''
  <rect x="40" y="96" width="960" height="142" rx="6" class="box"/>
  <text x="520" y="122" text-anchor="middle" class="mono-blue">ЭТАПЫ ФИЛЬТРАЦИИ КАНДИДАТА</text>
  <rect x="64" y="140" width="160" height="76" class="box-dark"/>
  <text x="144" y="170" text-anchor="middle" class="mono-bold">1. Скрининг</text>
  <text x="144" y="192" text-anchor="middle" class="label">Стек, опыт, мотивация</text>
  <line x1="224" y1="178" x2="254" y2="178" class="line" marker-end="url(#arrow)"/>
  <rect x="256" y="140" width="165" height="76" class="box-accent"/>
  <text x="338" y="170" text-anchor="middle" class="mono-blue">2. Техсекция</text>
  <text x="338" y="192" text-anchor="middle" class="label">Go, память, БД, HTTP</text>
  <line x1="421" y1="178" x2="451" y2="178" class="line-blue" marker-end="url(#arrowBlue)"/>
  <rect x="453" y="140" width="165" height="76" class="box"/>
  <text x="535" y="170" text-anchor="middle" class="mono-bold">3. Лайвкодинг</text>
  <text x="535" y="192" text-anchor="middle" class="label">Гонки, краевые входы</text>
  <line x1="618" y1="178" x2="648" y2="178" class="line-blue" marker-end="url(#arrowBlue)"/>
  <rect x="650" y="140" width="165" height="76" class="box-warm"/>
  <text x="732" y="170" text-anchor="middle" class="mono-orange">4. System Design</text>
  <text x="732" y="192" text-anchor="middle" class="label">NFR, трейдоффы, Highload</text>
  <line x1="815" y1="178" x2="845" y2="178" class="line-orange" marker-end="url(#arrowOrange)"/>
  <rect x="847" y="140" width="132" height="76" class="box-dark"/>
  <text x="913" y="170" text-anchor="middle" class="mono-bold">5. Bar-Raiser</text>
  <text x="913" y="192" text-anchor="middle" class="label">STAR и зрелость</text>

  <rect x="40" y="256" width="960" height="168" rx="6" class="box-dark"/>
  <text x="520" y="284" text-anchor="middle" class="mono-bold">ЦЕНА ОШИБКИ И ВЕС ТЕМ НА РАЗНЫХ ГРЕЙДАХ</text>
  <rect x="64" y="304" width="215" height="100" class="box"/>
  <text x="171" y="330" text-anchor="middle" class="mono-bold">JUNIOR</text>
  <text x="171" y="354" text-anchor="middle" class="label">70% синтаксис и stdlib</text>
  <text x="171" y="374" text-anchor="middle" class="label">30% базовые SQL/HTTP/гонки</text>
  <text x="171" y="394" text-anchor="middle" class="mono-sm">Ошибка = правка на ревью</text>
  <rect x="296" y="304" width="215" height="100" class="box-accent"/>
  <text x="403" y="330" text-anchor="middle" class="mono-blue">MIDDLE</text>
  <text x="403" y="354" text-anchor="middle" class="label">Типы, память, MVCC, брокеры</text>
  <text x="403" y="374" text-anchor="middle" class="label">Чистый код без гонок -race</text>
  <text x="403" y="394" text-anchor="middle" class="mono-sm">Ошибка = деградация сервиса</text>
  <rect x="528" y="304" width="215" height="100" class="box-warm"/>
  <text x="635" y="330" text-anchor="middle" class="mono-orange">SENIOR</text>
  <text x="635" y="354" text-anchor="middle" class="label">GMP, GC, pprof, System Design</text>
  <text x="635" y="374" text-anchor="middle" class="label">Отказоустойчивость и SLA</text>
  <text x="635" y="394" text-anchor="middle" class="mono-sm">Ошибка = простой продукта</text>
  <rect x="760" y="304" width="215" height="100" class="box"/>
  <text x="867" y="330" text-anchor="middle" class="mono-bold">STAFF</text>
  <text x="867" y="354" text-anchor="middle" class="label">1M RPS, Zero-GC, FinOps, DR</text>
  <text x="867" y="374" text-anchor="middle" class="label">Влияние на десятки команд</text>
  <text x="867" y="394" text-anchor="middle" class="mono-sm">Ошибка = кварталы рефакторинга</text>
''',
    },
    {
        "dir": "sources/1. Стратегия и анатомия технических собеседований",
        "filename": "short-answer-deep-dive-curve.svg",
        "w": 1040, "h": 460,
        "title": "АНАТОМИЯ ПЛОТНОГО ОТВЕТА: SHORT ANSWER + DEEP DIVE",
        "subtitle": "Как удержать высокий signal density и не потратить всё время секции на один вопрос",
        "caption": "Двухфазная схема ответа кандидата: 45-секундный Short Answer с точкой контроля перед Deep Dive",
        "alt": "Временная схема ответа кандидата: 0-45с короткий ответ, 45-60с точка контроля, далее Deep Dive",
        "body": '''
  <rect x="44" y="102" width="290" height="215" rx="6" class="box-accent"/>
  <text x="189" y="132" text-anchor="middle" class="mono-blue">0–45 СЕК · SHORT ANSWER</text>
  <rect x="66" y="152" width="246" height="44" class="box"/>
  <text x="189" y="179" text-anchor="middle" class="mono-bold">1. Прямое определение (BLUF)</text>
  <rect x="66" y="206" width="246" height="44" class="box"/>
  <text x="189" y="233" text-anchor="middle" class="mono">2. Главный инвариант / цифра</text>
  <rect x="66" y="260" width="246" height="40" class="box-dark"/>
  <text x="189" y="285" text-anchor="middle" class="label">3. Ключевой компромисс</text>

  <line x1="334" y1="210" x2="378" y2="210" class="line-blue" marker-end="url(#arrowBlue)"/>

  <rect x="382" y="102" width="270" height="215" rx="6" class="box-warm"/>
  <text x="517" y="132" text-anchor="middle" class="mono-orange">45–60 СЕК · ТОЧКА КОНТРОЛЯ</text>
  <rect x="404" y="156" width="226" height="68" class="box"/>
  <text x="517" y="184" text-anchor="middle" class="mono-bold">Пауза + выбор глубины</text>
  <text x="517" y="206" text-anchor="middle" class="label">«Разобрать память или идём дальше?»</text>
  <rect x="404" y="238" width="226" height="60" class="box-dark"/>
  <text x="517" y="264" text-anchor="middle" class="mono">Экономия времени секции</text>
  <text x="517" y="284" text-anchor="middle" class="label">Интервьюер сам задаёт вектор</text>

  <line x1="652" y1="180" x2="698" y2="180" class="line-orange" marker-end="url(#arrowOrange)"/>
  <line x1="652" y1="255" x2="698" y2="255" class="line-dash" marker-end="url(#arrow)"/>

  <rect x="702" y="102" width="294" height="102" rx="6" class="box-accent"/>
  <text x="849" y="132" text-anchor="middle" class="mono-blue">DEEP DIVE (1–2 МИН)</text>
  <text x="849" y="158" text-anchor="middle" class="label">Код Go, схема рантайма,</text>
  <text x="849" y="180" text-anchor="middle" class="label">ловушка или бенчмарк</text>

  <rect x="702" y="218" width="294" height="99" rx="6" class="box-dark"/>
  <text x="849" y="248" text-anchor="middle" class="mono-bold">ПЕРЕХОД К НОВОЙ ТЕМЕ</text>
  <text x="849" y="274" text-anchor="middle" class="label">Сэкономлены 3–4 минуты</text>
  <text x="849" y="294" text-anchor="middle" class="label">для проверки БД и конкурентности</text>

  <rect x="44" y="340" width="952" height="84" rx="6" class="box"/>
  <text x="520" y="370" text-anchor="middle" class="mono-bold">АНТИ-ПАТТЕРН «МОНОЛОГ НА 10 МИНУТ» → INSUFFICIENT SIGNAL</text>
  <text x="520" y="398" text-anchor="middle" class="sub">Даже верный 8-минутный рассказ про слайсы лишает интервьюера времени проверить SQL и горутины</text>
''',
    },

    # --- МОДУЛЬ 2 (3 схемы) ---
    {
        "dir": "sources/2. Junior — Язык Go, типы данных, ошибки и базовая стандартная библиотека",
        "filename": "slice-header-and-array.svg",
        "w": 1040, "h": 460,
        "title": "ЗАГОЛОВОК СЛАЙСА В ПАМЯТИ И РАЗДЕЛЯЕМЫЙ БАЗОВЫЙ МАССИВ",
        "subtitle": "Почему 24-байтный заголовок копируется по значению, но оба слайса указывают на общие элементы",
        "caption": "Устройство слайса в Go: 24-байтный заголовок {ptr, len, cap} и общий базовый массив",
        "alt": "Схема заголовка слайса {ptr, len, cap} и двух слайсов поверх одного базового массива",
        "body": '''
  <rect x="46" y="106" width="320" height="135" rx="6" class="box-accent"/>
  <text x="206" y="134" text-anchor="middle" class="mono-blue">СЛАЙС s (24 байта на amd64)</text>
  <rect x="66" y="150" width="90" height="72" class="box"/>
  <text x="111" y="178" text-anchor="middle" class="mono-bold">ptr</text>
  <text x="111" y="200" text-anchor="middle" class="mono-sm">0x1040</text>
  <rect x="161" y="150" width="90" height="72" class="box"/>
  <text x="206" y="178" text-anchor="middle" class="mono-bold">len = 2</text>
  <text x="206" y="200" text-anchor="middle" class="mono-sm">8 байт</text>
  <rect x="256" y="150" width="90" height="72" class="box"/>
  <text x="301" y="178" text-anchor="middle" class="mono-bold">cap = 4</text>
  <text x="301" y="200" text-anchor="middle" class="mono-sm">8 байт</text>

  <rect x="46" y="268" width="320" height="135" rx="6" class="box-warm"/>
  <text x="206" y="296" text-anchor="middle" class="mono-orange">СЛАЙС sub := s[:2] (копия заголовка)</text>
  <rect x="66" y="312" width="90" height="72" class="box"/>
  <text x="111" y="340" text-anchor="middle" class="mono-bold">ptr</text>
  <text x="111" y="362" text-anchor="middle" class="mono-sm">0x1040</text>
  <rect x="161" y="312" width="90" height="72" class="box"/>
  <text x="206" y="340" text-anchor="middle" class="mono-bold">len = 2</text>
  <text x="206" y="362" text-anchor="middle" class="mono-sm">8 байт</text>
  <rect x="256" y="312" width="90" height="72" class="box"/>
  <text x="301" y="340" text-anchor="middle" class="mono-bold">cap = 4</text>
  <text x="301" y="362" text-anchor="middle" class="mono-sm">тот же!</text>

  <line x1="366" y1="186" x2="462" y2="215" class="line-blue" marker-end="url(#arrowBlue)"/>
  <line x1="366" y1="348" x2="462" y2="245" class="line-orange" marker-end="url(#arrowOrange)"/>

  <rect x="466" y="118" width="530" height="205" rx="6" class="box"/>
  <text x="731" y="148" text-anchor="middle" class="mono-bold">БАЗОВЫЙ МАССИВ В ПАМЯТИ [4]string (адрес 0x1040)</text>
  <rect x="492" y="176" width="115" height="106" class="box-accent"/>
  <text x="549" y="214" text-anchor="middle" class="mono-bold">[0] "go"</text>
  <text x="549" y="242" text-anchor="middle" class="mono-sm">len &lt; cap</text>
  <rect x="615" y="176" width="115" height="106" class="box-accent"/>
  <text x="672" y="214" text-anchor="middle" class="mono-bold">[1] "http"</text>
  <text x="672" y="242" text-anchor="middle" class="mono-sm">общий!</text>
  <rect x="738" y="176" width="115" height="106" class="box-dark"/>
  <text x="795" y="214" text-anchor="middle" class="mono">[2] резерв</text>
  <text x="795" y="242" text-anchor="middle" class="mono-sm">append(sub)</text>
  <text x="795" y="262" text-anchor="middle" class="mono-orange">пишет сюда!</text>
  <rect x="861" y="176" width="115" height="106" class="box-dark"/>
  <text x="918" y="214" text-anchor="middle" class="mono">[3] резерв</text>
  <text x="918" y="242" text-anchor="middle" class="mono-sm">пока пусто</text>

  <rect x="466" y="340" width="530" height="84" rx="6" class="box-warm"/>
  <text x="731" y="370" text-anchor="middle" class="mono-orange">ПРАВИЛО БЕЗОПАСНОСТИ: s = append(s, x) + a[low:high:high]</text>
  <text x="731" y="396" text-anchor="middle" class="label">Трёхиндексный срез ограничивает cap, заставляя append выделить новый массив</text>
''',
    },
    {
        "dir": "sources/2. Junior — Язык Go, типы данных, ошибки и базовая стандартная библиотека",
        "filename": "interface-typed-nil-trap.svg",
        "w": 1040, "h": 460,
        "title": "ЛОВУШКА ТИПИЗИРОВАННОГО NIL В ИНТЕРФЕЙСЕ GO",
        "subtitle": "Почему интерфейс с нулевым указателем *CustomError внутри не равен nil",
        "caption": "Внутренняя пара (type, data) в интерфейсе error: чистый nil против типизированного *CustomError(nil)",
        "alt": "Сравнение чистого nil-интерфейса (nil, nil) и типизированного nil (*CustomError, nil)",
        "body": '''
  <rect x="48" y="102" width="450" height="230" rx="6" class="box-accent"/>
  <text x="273" y="134" text-anchor="middle" class="mono-blue">СЛУЧАЙ 1: ЧИСТЫЙ NIL (err == nil → true)</text>
  <rect x="88" y="160" width="170" height="86" class="box"/>
  <text x="173" y="194" text-anchor="middle" class="mono-bold">type (_type / itab)</text>
  <text x="173" y="220" text-anchor="middle" class="mono-blue">nil</text>
  <rect x="288" y="160" width="170" height="86" class="box"/>
  <text x="373" y="194" text-anchor="middle" class="mono-bold">data (указатель)</text>
  <text x="373" y="220" text-anchor="middle" class="mono-blue">nil</text>
  <text x="273" y="286" text-anchor="middle" class="mono">var err error = nil</text>
  <text x="273" y="310" text-anchor="middle" class="label">Оба слова интерфейса равны 0 → err == nil</text>

  <rect x="542" y="102" width="450" height="230" rx="6" class="box-warm"/>
  <text x="767" y="134" text-anchor="middle" class="mono-orange">СЛУЧАЙ 2: TYPED NIL (err == nil → FALSE)</text>
  <rect x="582" y="160" width="170" height="86" class="box"/>
  <text x="667" y="194" text-anchor="middle" class="mono-bold">type (itab)</text>
  <text x="667" y="220" text-anchor="middle" class="mono-orange">*CustomError</text>
  <rect x="782" y="160" width="170" height="86" class="box"/>
  <text x="867" y="194" text-anchor="middle" class="mono-bold">data (указатель)</text>
  <text x="867" y="220" text-anchor="middle" class="mono-blue">nil (0x0)</text>
  <text x="767" y="286" text-anchor="middle" class="mono">var ce *CustomError = nil; return ce</text>
  <text x="767" y="310" text-anchor="middle" class="label">Поле type не пустое → проверка if err != nil срабатывает</text>

  <rect x="48" y="352" width="944" height="72" rx="6" class="box-dark"/>
  <text x="520" y="382" text-anchor="middle" class="mono-bold">ЗОЛОТОЕ ПРАВИЛО ВОЗВРАТА ОШИБОК В GO</text>
  <text x="520" y="406" text-anchor="middle" class="sub">Функции всегда возвращают интерфейс error (а не *CustomError) и при успехе явно пишут return nil</text>
''',
    },
    {
        "dir": "sources/2. Junior — Язык Go, типы данных, ошибки и базовая стандартная библиотека",
        "filename": "error-wrapping-chain.svg",
        "w": 1040, "h": 460,
        "title": "ЦЕПОЧКА ОШИБОК %W: ERRORS.IS И ERRORS.AS / ERRORS.ASTYPE",
        "subtitle": "Как обёрнутые ошибки сохраняют исходный тип для программной обработки на верхних слоях",
        "caption": "Дерево обёрнутых ошибок (%w и errors.Join) и его обход функциями errors.Is и errors.AsType",
        "alt": "Диаграмма цепочки обёрнутых ошибок через %w и поиска по дереву через errors.Is и errors.AsType",
        "body": '''
  <rect x="48" y="110" width="270" height="125" rx="6" class="box"/>
  <text x="183" y="142" text-anchor="middle" class="mono-bold">HTTP Handler (верхний слой)</text>
  <text x="183" y="170" text-anchor="middle" class="mono">fmt.Errorf("pay: %w", err)</text>
  <text x="183" y="198" text-anchor="middle" class="label">Добавляет бизнес-контекст</text>

  <line x1="318" y1="172" x2="380" y2="172" class="line-blue" marker-end="url(#arrowBlue)"/>
  <text x="349" y="160" text-anchor="middle" class="mono-sm">Unwrap</text>

  <rect x="384" y="110" width="270" height="125" rx="6" class="box-accent"/>
  <text x="519" y="142" text-anchor="middle" class="mono-blue">Service Layer</text>
  <text x="519" y="170" text-anchor="middle" class="mono">fmt.Errorf("repo: %w", dbErr)</text>
  <text x="519" y="198" text-anchor="middle" class="label">Сохраняет дерево ошибок</text>

  <line x1="654" y1="172" x2="716" y2="172" class="line-orange" marker-end="url(#arrowOrange)"/>
  <text x="685" y="160" text-anchor="middle" class="mono-sm">Unwrap</text>

  <rect x="720" y="110" width="272" height="125" rx="6" class="box-warm"/>
  <text x="856" y="142" text-anchor="middle" class="mono-orange">Корневая причина</text>
  <text x="856" y="170" text-anchor="middle" class="mono-bold">sql.ErrNoRows / *RetryErr</text>
  <text x="856" y="198" text-anchor="middle" class="label">Sentinel или кастомная структура</text>

  <rect x="48" y="264" width="450" height="152" rx="6" class="box-dark"/>
  <text x="273" y="294" text-anchor="middle" class="mono-bold">errors.Is(err, sql.ErrNoRows)</text>
  <text x="273" y="324" text-anchor="middle" class="label">Рекурсивный обход Unwrap() / []error</text>
  <text x="273" y="348" text-anchor="middle" class="label">Сравнение значений по == или методу Is(error) bool</text>
  <text x="273" y="382" text-anchor="middle" class="mono-blue">Вместо хрупкого err == sql.ErrNoRows</text>

  <rect x="542" y="264" width="450" height="152" rx="6" class="box-accent"/>
  <text x="767" y="294" text-anchor="middle" class="mono-blue">errors.AsType[*RetryErr](err) (Go 1.26+)</text>
  <text x="767" y="324" text-anchor="middle" class="label">Поиск первого узла, приводимого к типу E</text>
  <text x="767" y="348" text-anchor="middle" class="label">Без объявления var target и ошибок указателя</text>
  <text x="767" y="382" text-anchor="middle" class="mono-orange">%v рвёт цепочку (используйте для границы)</text>
''',
    },

    # --- МОДУЛЬ 3 (2 схемы) ---
    {
        "dir": "sources/3. Junior — Базовая конкурентность, HTTP, SQL и основы Linux",
        "filename": "goroutine-vs-os-thread-stack.svg",
        "w": 1040, "h": 460,
        "title": "ГОРУТИНА ПРОТИВ ПОТОКА ОС: СТЕК И ПЕРЕКЛЮЧЕНИЕ",
        "subtitle": "Почему в одном Go-процессе спокойно живут сотни тысяч горутин",
        "caption": "Сравнение стартового стека, стоимости переключения и планирования горутин (2 КБ) и потоков ОС (1–8 МБ)",
        "alt": "Сравнение потока ОС со стеком 1-8 МБ и горутины со стартовым стеком 2 КБ и M:N мультиплексированием",
        "body": '''
  <rect x="48" y="102" width="445" height="225" rx="6" class="box-warm"/>
  <text x="270" y="134" text-anchor="middle" class="mono-orange">ПОТОК ОС (OS THREAD)</text>
  <rect x="76" y="156" width="388" height="46" class="box"/>
  <text x="270" y="184" text-anchor="middle" class="mono-bold">Фиксированный стек: 1–8 МБ</text>
  <rect x="76" y="214" width="388" height="46" class="box-dark"/>
  <text x="270" y="242" text-anchor="middle" class="mono">Переключение через ядро: ~1–2 мкс</text>
  <rect x="76" y="272" width="388" height="38" class="box"/>
  <text x="270" y="296" text-anchor="middle" class="label">100 000 потоков ≈ сотни ГБ виртуальной памяти</text>

  <rect x="546" y="102" width="445" height="225" rx="6" class="box-accent"/>
  <text x="768" y="134" text-anchor="middle" class="mono-blue">ГОРУТИНА GO (GOROUTINE)</text>
  <rect x="574" y="156" width="388" height="46" class="box"/>
  <text x="768" y="184" text-anchor="middle" class="mono-bold">Динамический стек: старт с 2 КБ</text>
  <rect x="574" y="214" width="388" height="46" class="box-dark"/>
  <text x="768" y="242" text-anchor="middle" class="mono">Переключение в user-space: ~100–200 нс</text>
  <rect x="574" y="272" width="388" height="38" class="box"/>
  <text x="768" y="296" text-anchor="middle" class="label">100 000 горутин ≈ ~200–300 МБ RAM</text>

  <rect x="48" y="348" width="943" height="78" rx="6" class="box"/>
  <text x="519" y="378" text-anchor="middle" class="mono-bold">M:N МУЛЬТИПЛЕКСИРОВАНИЕ + КОНКУРЕНТНОСТЬ != ПАРАЛЛЕЛИЗМ</text>
  <text x="519" y="404" text-anchor="middle" class="sub">Конкурентность — структура независимых задач; параллелизм — их физическое выполнение на разных ядрах CPU</text>
''',
    },
    {
        "dir": "sources/3. Junior — Базовая конкурентность, HTTP, SQL и основы Linux",
        "filename": "channel-states-matrix.svg",
        "w": 1040, "h": 460,
        "title": "АКСИОМЫ ОПЕРАЦИЙ НАД КАНАЛАМИ В РАЗНЫХ СОСТОЯНИЯХ",
        "subtitle": "Матрица поведения send, receive и close для nil, открытого и закрытого каналов",
        "caption": "Полная матрица поведения операций send, receive и close в зависимости от состояния канала Go",
        "alt": "Таблица аксиом каналов: nil, открытый и закрытый канал при отправке, чтении и закрытии",
        "body": '''
  <rect x="48" y="98" width="220" height="54" class="box-dark"/>
  <text x="158" y="130" text-anchor="middle" class="mono-bold">ОПЕРАЦИЯ</text>
  <rect x="276" y="98" width="232" height="54" class="box-dark"/>
  <text x="392" y="130" text-anchor="middle" class="mono-bold">nil КАНАЛ (var ch chan T)</text>
  <rect x="516" y="98" width="232" height="54" class="box-accent"/>
  <text x="632" y="130" text-anchor="middle" class="mono-blue">ОТКРЫТЫЙ КАНАЛ</text>
  <rect x="756" y="98" width="236" height="54" class="box-warm"/>
  <text x="874" y="130" text-anchor="middle" class="mono-orange">ЗАКРЫТЫЙ КАНАЛ</text>

  <rect x="48" y="162" width="220" height="78" class="box"/>
  <text x="158" y="206" text-anchor="middle" class="mono-bold">ch &lt;- val (Send)</text>
  <rect x="276" y="162" width="232" height="78" class="box-warm"/>
  <text x="392" y="196" text-anchor="middle" class="mono-orange">Блокируется навсегда</text>
  <text x="392" y="218" text-anchor="middle" class="label">(отключает ветку select)</text>
  <rect x="516" y="162" width="232" height="78" class="box"/>
  <text x="632" y="196" text-anchor="middle" class="mono">Запись или ждёт места</text>
  <text x="632" y="218" text-anchor="middle" class="label">в буфере / получателя</text>
  <rect x="756" y="162" width="236" height="78" class="box-warm"/>
  <text x="874" y="196" text-anchor="middle" class="mono-orange">PANIC</text>
  <text x="874" y="218" text-anchor="middle" class="label">send on closed channel</text>

  <rect x="48" y="248" width="220" height="78" class="box"/>
  <text x="158" y="292" text-anchor="middle" class="mono-bold">v, ok := &lt;-ch (Recv)</text>
  <rect x="276" y="248" width="232" height="78" class="box-warm"/>
  <text x="392" y="282" text-anchor="middle" class="mono-orange">Блокируется навсегда</text>
  <text x="392" y="304" text-anchor="middle" class="label">(полезно в select fan-in)</text>
  <rect x="516" y="248" width="232" height="78" class="box"/>
  <text x="632" y="282" text-anchor="middle" class="mono">Читает или ждёт данные</text>
  <text x="632" y="304" text-anchor="middle" class="label">ok == true</text>
  <rect x="756" y="248" width="236" height="78" class="box-accent"/>
  <text x="874" y="282" text-anchor="middle" class="mono-blue">Мгновенно (zero, false)</text>
  <text x="874" y="304" text-anchor="middle" class="label">после дочитывания буфера</text>

  <rect x="48" y="334" width="220" height="84" class="box"/>
  <text x="158" y="381" text-anchor="middle" class="mono-bold">close(ch)</text>
  <rect x="276" y="334" width="232" height="84" class="box-warm"/>
  <text x="392" y="370" text-anchor="middle" class="mono-orange">PANIC</text>
  <text x="392" y="392" text-anchor="middle" class="label">close of nil channel</text>
  <rect x="516" y="334" width="232" height="84" class="box-accent"/>
  <text x="632" y="370" text-anchor="middle" class="mono-blue">Закрывает канал</text>
  <text x="632" y="392" text-anchor="middle" class="label">Будит всех читателей (broadcast)</text>
  <rect x="756" y="334" width="236" height="84" class="box-warm"/>
  <text x="874" y="370" text-anchor="middle" class="mono-orange">PANIC</text>
  <text x="874" y="392" text-anchor="middle" class="label">close of closed channel</text>
''',
    },

    # --- МОДУЛЬ 4 (4 схемы) ---
    {
        "dir": "sources/4. Middle — Внутреннее устройство типов, память и конкурентные паттерны",
        "filename": "swiss-tables-vs-hmap.svg",
        "w": 1040, "h": 460,
        "title": "ЭВОЛЮЦИЯ MAP В GO: КЛАССИЧЕСКИЙ HMAP ПРОТИВ SWISS TABLES (1.24+)",
        "subtitle": "Почему удаление delete() не сдвигает элементы и как 8-слотовые группы ускоряют поиск",
        "caption": "Сравнение классической карты Go (hmap с overflow-бакетами) и Swiss Tables в Go 1.24+ (открытая адресация и контрольные байты)",
        "alt": "Сравнение архитектуры hmap до Go 1.23 и Swiss Tables в Go 1.24+",
        "body": '''
  <rect x="48" y="102" width="445" height="238" rx="6" class="box"/>
  <text x="270" y="132" text-anchor="middle" class="mono-bold">ДО GO 1.23: HMAP + БАКЕТЫ</text>
  <rect x="74" y="152" width="165" height="62" class="box-dark"/>
  <text x="156" y="178" text-anchor="middle" class="mono-bold">hmap (count, B)</text>
  <text x="156" y="198" text-anchor="middle" class="label">buckets pointer</text>
  <line x1="239" y1="183" x2="274" y2="183" class="line" marker-end="url(#arrow)"/>
  <rect x="278" y="152" width="190" height="90" class="box-accent"/>
  <text x="373" y="178" text-anchor="middle" class="mono-blue">bmap (8 слотов)</text>
  <text x="373" y="198" text-anchor="middle" class="mono-sm">tophash[8] | keys | vals</text>
  <text x="373" y="218" text-anchor="middle" class="label">delete ставит emptyOne</text>
  <line x1="373" y1="242" x2="373" y2="272" class="line-orange" marker-end="url(#arrowOrange)"/>
  <rect x="278" y="274" width="190" height="46" class="box-warm"/>
  <text x="373" y="302" text-anchor="middle" class="mono-orange">overflow bucket (pointer)</text>

  <rect x="546" y="102" width="445" height="238" rx="6" class="box-accent"/>
  <text x="768" y="132" text-anchor="middle" class="mono-blue">GO 1.24+: SWISS TABLES</text>
  <rect x="572" y="152" width="394" height="58" class="box"/>
  <text x="769" y="177" text-anchor="middle" class="mono-bold">Control Word (8 байт = 8 слотов группы)</text>
  <text x="769" y="197" text-anchor="middle" class="mono-sm">0x80=empty · 0xFE=deleted · 0xxxxxxx=h2(7 бит)</text>
  <line x1="769" y1="210" x2="769" y2="238" class="line-blue" marker-end="url(#arrowBlue)"/>
  <rect x="572" y="242" width="394" height="78" class="box-dark"/>
  <text x="769" y="268" text-anchor="middle" class="mono-bold">Параллельная SWAR-проверка 8 слотов</text>
  <text x="769" y="290" text-anchor="middle" class="label">Открытая адресация без цепочек overflow-бакетов</text>
  <text x="769" y="308" text-anchor="middle" class="mono-sm">Слоты [K0,V0 | K1,V1 ... K7,V7] рядом в кэш-линии</text>

  <rect x="48" y="356" width="943" height="68" rx="6" class="box-warm"/>
  <text x="519" y="384" text-anchor="middle" class="mono-orange">ФАКТ: ПРИ DELETE(M, K) ЭЛЕМЕНТЫ В БАКЕТЕ НЕ СДВИГАЮТСЯ</text>
  <text x="519" y="406" text-anchor="middle" class="label">Ячейка лишь помечается свободной/tombstone (deleted); переупаковка происходит только при росте или эвакуации</text>
''',
    },
    {
        "dir": "sources/4. Middle — Внутреннее устройство типов, память и конкурентные паттерны",
        "filename": "escape-analysis-stack-heap.svg",
        "w": 1040, "h": 460,
        "title": "СТЕК ГОРУТИНЫ ПРОТИВ КУЧИ И АНАЛИЗ ПОБЕГА (ESCAPE ANALYSIS)",
        "subtitle": "Как компилятор на этапе сборки решает, где разместить переменную (-gcflags=-m)",
        "caption": "Схема принятия решения анализом побега: размещение на стеке горутины или побег в кучу (heap)",
        "alt": "Схема работы Escape Analysis: четыре частые причины побега переменной в кучу",
        "body": '''
  <rect x="48" y="106" width="325" height="225" rx="6" class="box-accent"/>
  <text x="210" y="136" text-anchor="middle" class="mono-blue">СТЕК ГОРУТИНЫ (STACK)</text>
  <rect x="74" y="156" width="273" height="58" class="box"/>
  <text x="210" y="182" text-anchor="middle" class="mono-bold">Сдвиг SP за 1 инструкцию</text>
  <text x="210" y="202" text-anchor="middle" class="label">Очищается мгновенно при return</text>
  <rect x="74" y="232" width="273" height="78" class="box-dark"/>
  <text x="210" y="260" text-anchor="middle" class="mono-bold">0 нагрузки на GC</text>
  <text x="210" y="282" text-anchor="middle" class="label">does not escape в -gcflags=-m</text>

  <rect x="405" y="106" width="230" height="225" rx="6" class="box"/>
  <text x="520" y="136" text-anchor="middle" class="mono-bold">ТРИГГЕРЫ ПОБЕГА</text>
  <rect x="422" y="152" width="196" height="36" class="box-warm"/>
  <text x="520" y="175" text-anchor="middle" class="mono-sm">1. Возврат &amp;localVar</text>
  <rect x="422" y="196" width="196" height="36" class="box-warm"/>
  <text x="520" y="219" text-anchor="middle" class="mono-sm">2. Передача в интерфейс / any</text>
  <rect x="422" y="240" width="196" height="36" class="box-warm"/>
  <text x="520" y="263" text-anchor="middle" class="mono-sm">3. Захват замыканием / go</text>
  <rect x="422" y="284" width="196" height="36" class="box-warm"/>
  <text x="520" y="307" text-anchor="middle" class="mono-sm">4. make([]T, n) (n не const)</text>

  <line x1="635" y1="218" x2="668" y2="218" class="line-orange" marker-end="url(#arrowOrange)"/>

  <rect x="672" y="106" width="320" height="225" rx="6" class="box-warm"/>
  <text x="832" y="136" text-anchor="middle" class="mono-orange">КУЧА (HEAP · MALLOCGC)</text>
  <rect x="698" y="156" width="268" height="58" class="box"/>
  <text x="832" y="182" text-anchor="middle" class="mono-bold">mcache / mcentral / mheap</text>
  <text x="832" y="202" text-anchor="middle" class="label">escapes to heap в -gcflags=-m</text>
  <rect x="698" y="232" width="268" height="78" class="box-dark"/>
  <text x="832" y="260" text-anchor="middle" class="mono-orange">Работа для Tri-Color GC</text>
  <text x="832" y="282" text-anchor="middle" class="label">Участвует в фазе Mark и Sweep</text>

  <rect x="48" y="352" width="944" height="70" rx="6" class="box-dark"/>
  <text x="520" y="380" text-anchor="middle" class="mono-bold">ПОДВОХ: ПЕРЕДАЧА УКАЗАТЕЛЯ ВНИЗ НЕ ОБЯЗАТЕЛЬНО ВЕДЁТ В КУЧУ</text>
  <text x="520" y="404" text-anchor="middle" class="label">Если указатель не переживает время жизни вызывающей функции, переменная остаётся на стеке</text>
''',
    },
    {
        "dir": "sources/4. Middle — Внутреннее устройство типов, память и конкурентные паттерны",
        "filename": "struct-alignment-padding.svg",
        "w": 1040, "h": 460,
        "title": "ВЫРАВНИВАНИЕ ПОЛЕЙ СТРУКТУР, PADDING И ЛОЖНОЕ РАЗДЕЛЕНИЕ",
        "subtitle": "Как порядок полей сжимает структуру с 24 до 16 байт и зачем разделять горячие счётчики",
        "caption": "Сравнение неоптимальной (24 байта) и выровненной (16 байт) раскладки полей структуры в памяти amd64",
        "alt": "Диаграмма байтовых сдвигов полей struct {bool, int64, bool} (24B) и {int64, bool, bool} (16B)",
        "body": '''
  <rect x="48" y="102" width="944" height="128" rx="6" class="box-warm"/>
  <text x="520" y="130" text-anchor="middle" class="mono-orange">НЕУДАЧНЫЙ ПОРЯДОК: struct { Active bool; ID int64; Flag bool } → 24 БАЙТА</text>
  <rect x="74" y="148" width="44" height="58" class="box"/>
  <text x="96" y="182" text-anchor="middle" class="mono-sm">bool</text>
  <rect x="118" y="148" width="220" height="58" class="box-dark"/>
  <text x="228" y="182" text-anchor="middle" class="mono-orange">7 байт PADDING</text>
  <rect x="338" y="148" width="270" height="58" class="box-accent"/>
  <text x="473" y="182" text-anchor="middle" class="mono-blue">ID int64 (8 байт)</text>
  <rect x="608" y="148" width="44" height="58" class="box"/>
  <text x="630" y="182" text-anchor="middle" class="mono-sm">bool</text>
  <rect x="652" y="148" width="220" height="58" class="box-dark"/>
  <text x="762" y="182" text-anchor="middle" class="mono-orange">7 байт PADDING</text>
  <text x="928" y="182" text-anchor="middle" class="mono-bold">24 B</text>

  <rect x="48" y="246" width="944" height="114" rx="6" class="box-accent"/>
  <text x="520" y="274" text-anchor="middle" class="mono-blue">ПЛОТНЫЙ ПОРЯДОК: struct { ID int64; Active bool; Flag bool } → 16 БАЙТ (-33% ПАМЯТИ)</text>
  <rect x="74" y="292" width="270" height="52" class="box"/>
  <text x="209" y="323" text-anchor="middle" class="mono-blue">ID int64 (8 байт)</text>
  <rect x="344" y="292" width="46" height="52" class="box"/>
  <text x="367" y="323" text-anchor="middle" class="mono-sm">bool</text>
  <rect x="390" y="292" width="46" height="52" class="box"/>
  <text x="413" y="323" text-anchor="middle" class="mono-sm">bool</text>
  <rect x="436" y="292" width="175" height="52" class="box-dark"/>
  <text x="523" y="323" text-anchor="middle" class="mono-sm">6 байт padding</text>
  <text x="665" y="323" text-anchor="middle" class="mono-bold">16 B</text>

  <rect x="48" y="376" width="944" height="54" rx="6" class="box-dark"/>
  <text x="520" y="408" text-anchor="middle" class="mono-bold">FALSE SHARING: соседние atomic-счётчики на одной 64B кэш-линии сбрасывают L1-кэш разных ядер CPU</text>
''',
    },
    {
        "dir": "sources/4. Middle — Внутреннее устройство типов, память и конкурентные паттерны",
        "filename": "hchan-internal-structure.svg",
        "w": 1040, "h": 460,
        "title": "ВНУТРЕННЕЕ УСТРОЙСТВО КАНАЛА GO (RUNTIME.HCHAN)",
        "subtitle": "Кольцевой буфер, очереди ожидающих горутин sendq/recvq (sudog) и внутренний замок hchan.lock",
        "caption": "Архитектура структуры runtime.hchan: кольцевой буфер, индексы sendx/recvx, очереди sudog и мьютекс",
        "alt": "Схема структуры runtime.hchan: кольцевой буфер buf, sendq, recvq и мьютекс lock",
        "body": '''
  <rect x="48" y="102" width="300" height="240" rx="6" class="box-accent"/>
  <text x="198" y="132" text-anchor="middle" class="mono-blue">СТРУКТУРА runtime.hchan</text>
  <rect x="72" y="150" width="252" height="36" class="box"/>
  <text x="198" y="173" text-anchor="middle" class="mono">qcount · dataqsiz · elemsize</text>
  <rect x="72" y="194" width="252" height="36" class="box"/>
  <text x="198" y="217" text-anchor="middle" class="mono">sendx · recvx · closed</text>
  <rect x="72" y="238" width="252" height="36" class="box-dark"/>
  <text x="198" y="261" text-anchor="middle" class="mono-bold">lock (внутренний mutex)</text>
  <rect x="72" y="282" width="252" height="44" class="box-warm"/>
  <text x="198" y="309" text-anchor="middle" class="mono-orange">buf (указатель на массив)</text>

  <line x1="348" y1="304" x2="405" y2="304" class="line-orange" marker-end="url(#arrowOrange)"/>

  <rect x="410" y="102" width="582" height="118" rx="6" class="box"/>
  <text x="701" y="132" text-anchor="middle" class="mono-bold">ОЧЕРЕДИ ОЖИДАНИЯ (waitq → *sudog)</text>
  <rect x="435" y="150" width="255" height="52" class="box-warm"/>
  <text x="562" y="173" text-anchor="middle" class="mono-orange">sendq (пишущие G)</text>
  <text x="562" y="192" text-anchor="middle" class="label">Паркуются (gopark) при полном buf</text>
  <rect x="712" y="150" width="255" height="52" class="box-accent"/>
  <text x="839" y="173" text-anchor="middle" class="mono-blue">recvq (читающие G)</text>
  <text x="839" y="192" text-anchor="middle" class="label">Паркуются при пустом buf</text>

  <rect x="410" y="236" width="582" height="106" rx="6" class="box-dark"/>
  <text x="701" y="264" text-anchor="middle" class="mono-bold">КОЛЬЦЕВОЙ БУФЕР (dataqsiz = 4)</text>
  <rect x="446" y="280" width="120" height="44" class="box"/>
  <text x="506" y="307" text-anchor="middle" class="mono">[0] elem A</text>
  <rect x="576" y="280" width="120" height="44" class="box"/>
  <text x="636" y="307" text-anchor="middle" class="mono">[1] elem B</text>
  <rect x="706" y="280" width="120" height="44" class="box-accent"/>
  <text x="766" y="307" text-anchor="middle" class="mono-blue">[2] sendx→</text>
  <rect x="836" y="280" width="120" height="44" class="box-dark"/>
  <text x="896" y="307" text-anchor="middle" class="label">[3] пусто</text>

  <rect x="48" y="362" width="944" height="62" rx="6" class="box"/>
  <text x="520" y="390" text-anchor="middle" class="mono-bold">ПРЯМОЕ КОПИРОВАНИЕ СТЕК → СТЕК</text>
  <text x="520" y="411" text-anchor="middle" class="sub">Если в recvq уже ждёт получатель, отправитель пишет значение прямо в его стек, минуя буфер</text>
''',
    },

    # --- МОДУЛЬ 5 (4 схемы) ---
    {
        "dir": "sources/5. Middle — Промышленный бэкенд, базы данных, брокеры и безопасность",
        "filename": "http-transport-pool-and-h2.svg",
        "w": 1040, "h": 460,
        "title": "ПУЛ СОЕДИНЕНИЙ HTTP.TRANSPORT И СБОРКА ДЕСКРИПТОРОВ",
        "subtitle": "Почему MaxIdleConnsPerHost=2 по умолчанию режет Keep-Alive и зачем дочитывать resp.Body",
        "caption": "Жизненный цикл соединения в http.Transport: пул idle-сокетов, MaxIdleConnsPerHost и утечки при незакрытом Body",
        "alt": "Схема пула соединений http.Transport и возврата Keep-Alive сокета после Body.Close",
        "body": '''
  <rect x="48" y="106" width="230" height="190" rx="6" class="box-accent"/>
  <text x="163" y="136" text-anchor="middle" class="mono-blue">HTTP.CLIENT</text>
  <rect x="68" y="158" width="190" height="52" class="box"/>
  <text x="163" y="182" text-anchor="middle" class="mono-bold">Timeout = 5s</text>
  <text x="163" y="200" text-anchor="middle" class="label">Не используйте DefaultClient</text>
  <rect x="68" y="224" width="190" height="52" class="box-dark"/>
  <text x="163" y="248" text-anchor="middle" class="mono">NewRequestWithContext</text>
  <text x="163" y="266" text-anchor="middle" class="label">Отмена от клиента вниз</text>

  <line x1="278" y1="201" x2="328" y2="201" class="line-blue" marker-end="url(#arrowBlue)"/>

  <rect x="332" y="106" width="350" height="190" rx="6" class="box"/>
  <text x="507" y="136" text-anchor="middle" class="mono-bold">HTTP.TRANSPORT (ПУЛ ПО ХОСТАМ)</text>
  <rect x="356" y="158" width="302" height="54" class="box-warm"/>
  <text x="507" y="182" text-anchor="middle" class="mono-orange">MaxIdleConnsPerHost (дефолт: 2)</text>
  <text x="507" y="200" text-anchor="middle" class="label">Для одного апстрима поднимайте до 100+</text>
  <rect x="356" y="224" width="302" height="52" class="box-dark"/>
  <text x="507" y="248" text-anchor="middle" class="mono">MaxConnsPerHost · IdleConnTimeout</text>
  <text x="507" y="266" text-anchor="middle" class="label">Защита от TIME_WAIT и перегрузки портов</text>

  <line x1="682" y1="176" x2="732" y2="176" class="line-blue" marker-end="url(#arrowBlue)"/>
  <line x1="682" y1="240" x2="732" y2="240" class="line-orange" marker-end="url(#arrowOrange)"/>

  <rect x="736" y="106" width="256" height="90" rx="6" class="box-accent"/>
  <text x="864" y="136" text-anchor="middle" class="mono-blue">Body дочитан + Close()</text>
  <text x="864" y="162" text-anchor="middle" class="label">TCP-сокет возвращается</text>
  <text x="864" y="182" text-anchor="middle" class="label">в idle-пул Keep-Alive</text>

  <rect x="736" y="206" width="256" height="90" rx="6" class="box-warm"/>
  <text x="864" y="236" text-anchor="middle" class="mono-orange">Body не закрыт / не дочитан</text>
  <text x="864" y="262" text-anchor="middle" class="label">Утечка горутин readLoop/writeLoop</text>
  <text x="864" y="282" text-anchor="middle" class="label">и исчерпание FD процесса</text>

  <rect x="48" y="320" width="944" height="102" rx="6" class="box-dark"/>
  <text x="520" y="352" text-anchor="middle" class="mono-bold">HTTP/2 ПРОТИВ HTTP/3 (QUIC) НА СОБЕСЕДОВАНИИ</text>
  <text x="520" y="378" text-anchor="middle" class="sub">HTTP/2 мультиплексирует потоки поверх одного TCP (остаётся TCP head-of-line blocking при потере пакетов)</text>
  <text x="520" y="402" text-anchor="middle" class="label">HTTP/3 переносит мультиплексирование на UDP/QUIC с независимыми потоками и 0-RTT рукопожатием</text>
''',
    },
    {
        "dir": "sources/5. Middle — Промышленный бэкенд, базы данных, брокеры и безопасность",
        "filename": "mvcc-isolation-anomalies.svg",
        "w": 1040, "h": 460,
        "title": "MVCC В POSTGRESQL И МАТРИЦА АНОМАЛИЙ ИЗОЛЯЦИИ",
        "subtitle": "Как кортежи xmin/xmax дают снимки без блокировки читателей и где всё же возникает Write Skew",
        "caption": "Схема версий строк (xmin/xmax) в PostgreSQL MVCC и матрица допускаемых аномалий на 4 уровнях изоляции",
        "alt": "Схема MVCC с xmin/xmax и таблица аномалий Dirty Read, Non-Repeatable Read, Phantom и Write Skew",
        "body": '''
  <rect x="48" y="102" width="445" height="232" rx="6" class="box-accent"/>
  <text x="270" y="132" text-anchor="middle" class="mono-blue">ВЕРСИИ СТРОКИ В POSTGRESQL (MVCC)</text>
  <rect x="74" y="152" width="180" height="74" class="box"/>
  <text x="164" y="180" text-anchor="middle" class="mono-bold">Tuple v1 (balance=100)</text>
  <text x="164" y="204" text-anchor="middle" class="mono-sm">xmin=40 · xmax=45</text>
  <line x1="254" y1="189" x2="288" y2="189" class="line-blue" marker-end="url(#arrowBlue)"/>
  <rect x="292" y="152" width="175" height="74" class="box-warm"/>
  <text x="379" y="180" text-anchor="middle" class="mono-orange">Tuple v2 (balance=70)</text>
  <text x="379" y="204" text-anchor="middle" class="mono-sm">xmin=45 · xmax=0</text>
  <rect x="74" y="242" width="393" height="72" class="box-dark"/>
  <text x="270" y="270" text-anchor="middle" class="mono">Снимок TX #42 видит v1; TX #46 видит v2</text>
  <text x="270" y="294" text-anchor="middle" class="label">Мёртвые версии v1 позже вычищает VACUUM (без отката undo-лога)</text>

  <rect x="526" y="102" width="466" height="232" rx="6" class="box"/>
  <text x="759" y="132" text-anchor="middle" class="mono-bold">АНОМАЛИИ ПО УРОВНЯМ POSTGRESQL</text>
  <rect x="546" y="152" width="426" height="40" class="box-dark"/>
  <text x="759" y="177" text-anchor="middle" class="mono-sm">Read Committed: Non-Repeatable + Phantom + Write Skew</text>
  <rect x="546" y="200" width="426" height="40" class="box-accent"/>
  <text x="759" y="225" text-anchor="middle" class="mono-sm">Repeatable Read: снимки без Phantom, но ВОЗМОЖЕН Write Skew</text>
  <rect x="546" y="248" width="426" height="40" class="box-warm"/>
  <text x="759" y="273" text-anchor="middle" class="mono-sm">Serializable (SSI): 0 аномалий (ретрай при serialization_failure)</text>
  <text x="759" y="314" text-anchor="middle" class="label">Dirty Read в PostgreSQL невозможен даже на Read Uncommitted</text>

  <rect x="48" y="352" width="944" height="72" rx="6" class="box-dark"/>
  <text x="520" y="382" text-anchor="middle" class="mono-bold">ОТЛИЧИЕ ОТ MYSQL INNODB</text>
  <text x="520" y="406" text-anchor="middle" class="sub">PostgreSQL хранит старые версии прямо в heap-страницах и чистит их VACUUM, а InnoDB держит их в отдельном Undo Log</text>
''',
    },
    {
        "dir": "sources/5. Middle — Промышленный бэкенд, базы данных, брокеры и безопасность",
        "filename": "kafka-partitions-and-outbox.svg",
        "w": 1040, "h": 460,
        "title": "ПАРТИЦИИ KAFKA, CONSUMER GROUPS И TRANSACTIONAL OUTBOX",
        "subtitle": "Почему порядок гарантирован только в пределах партиции и как убрать dual-write между БД и брокером",
        "caption": "Схема записи через Transactional Outbox в партиционированный топик Kafka и чтение Consumer Group",
        "alt": "Схема Transactional Outbox (PostgreSQL + Relay) и распределения партиций Kafka по консьюмерам",
        "body": '''
  <rect x="44" y="106" width="230" height="190" rx="6" class="box-accent"/>
  <text x="159" y="136" text-anchor="middle" class="mono-blue">POSTGRESQL (1 TX)</text>
  <rect x="64" y="156" width="190" height="52" class="box"/>
  <text x="159" y="186" text-anchor="middle" class="mono-bold">INSERT orders</text>
  <rect x="64" y="218" width="190" height="52" class="box-warm"/>
  <text x="159" y="248" text-anchor="middle" class="mono-orange">INSERT outbox_events</text>

  <line x1="274" y1="244" x2="328" y2="244" class="line-orange" marker-end="url(#arrowOrange)"/>

  <rect x="332" y="156" width="175" height="140" rx="6" class="box-dark"/>
  <text x="419" y="192" text-anchor="middle" class="mono-bold">Relay / CDC</text>
  <text x="419" y="220" text-anchor="middle" class="label">Читает outbox / WAL</text>
  <text x="419" y="244" text-anchor="middle" class="label">key = order_id</text>
  <text x="419" y="268" text-anchor="middle" class="mono-sm">acks = all</text>

  <line x1="507" y1="201" x2="555" y2="156" class="line-blue" marker-end="url(#arrowBlue)"/>
  <line x1="507" y1="225" x2="555" y2="256" class="line-blue" marker-end="url(#arrowBlue)"/>

  <rect x="559" y="106" width="215" height="190" rx="6" class="box"/>
  <text x="666" y="134" text-anchor="middle" class="mono-bold">KAFKA TOPIC (orders)</text>
  <rect x="577" y="148" width="179" height="40" class="box-accent"/>
  <text x="666" y="173" text-anchor="middle" class="mono-sm">Partition 0 [0,1,2,3]</text>
  <rect x="577" y="196" width="179" height="40" class="box-accent"/>
  <text x="666" y="221" text-anchor="middle" class="mono-sm">Partition 1 [0,1,2]</text>
  <rect x="577" y="244" width="179" height="40" class="box-dark"/>
  <text x="666" y="269" text-anchor="middle" class="mono-sm">Partition 2 [0,1,2,3]</text>

  <line x1="774" y1="168" x2="824" y2="168" class="line-blue" marker-end="url(#arrowBlue)"/>
  <line x1="774" y1="216" x2="824" y2="216" class="line-blue" marker-end="url(#arrowBlue)"/>

  <rect x="828" y="106" width="168" height="190" rx="6" class="box-warm"/>
  <text x="912" y="134" text-anchor="middle" class="mono-orange">CONSUMER GROUP</text>
  <rect x="844" y="152" width="136" height="44" class="box"/>
  <text x="912" y="179" text-anchor="middle" class="mono-sm">Worker A (P0)</text>
  <rect x="844" y="206" width="136" height="44" class="box"/>
  <text x="912" y="233" text-anchor="middle" class="mono-sm">Worker B (P1, P2)</text>
  <text x="912" y="278" text-anchor="middle" class="label">+ таблица inbox</text>

  <rect x="44" y="320" width="952" height="102" rx="6" class="box-dark"/>
  <text x="520" y="352" text-anchor="middle" class="mono-bold">ПОЧЕМУ СХЕМА ГАРАНТИРУЕТ AT-LEAST-ONCE + ПОРЯДОК ПО ЗАКАЗУ</text>
  <text x="520" y="378" text-anchor="middle" class="sub">Один заказ с ключом order_id всегда попадает в одну партицию; дубли от ретраев отсекает уникальный ключ в таблице inbox</text>
  <text x="520" y="402" text-anchor="middle" class="label">Число активных консьюмеров в одной группе не превышает число партиций топика</text>
''',
    },
    {
        "dir": "sources/5. Middle — Промышленный бэкенд, базы данных, брокеры и безопасность",
        "filename": "oauth2-pkce-and-mtls.svg",
        "w": 1040, "h": 460,
        "title": "КОНТУРЫ БЕЗОПАСНОСТИ: OAUTH2 + PKCE НА КРАЮ И MTLS ВНУТРИ",
        "subtitle": "Разделение аутентификации пользователя (OIDC/JWT) и взаимной проверки сервисов (mTLS)",
        "caption": "Схема защиты трафика: внешний контур OAuth2 Authorization Code + PKCE и внутренний mesh на mTLS",
        "alt": "Схема аутентификации клиента по OAuth2/PKCE/JWT и межсервисного mTLS",
        "body": '''
  <rect x="48" y="110" width="220" height="200" rx="6" class="box"/>
  <text x="158" y="142" text-anchor="middle" class="mono-bold">КЛИЕНТ (SPA / App)</text>
  <text x="158" y="172" text-anchor="middle" class="label">1. Генерирует PKCE</text>
  <text x="158" y="192" text-anchor="middle" class="mono-sm">code_verifier → challenge</text>
  <text x="158" y="226" text-anchor="middle" class="label">2. Получает ID + Access</text>
  <text x="158" y="246" text-anchor="middle" class="mono-sm">короткий JWT (5–15 мин)</text>
  <text x="158" y="280" text-anchor="middle" class="label">3. Отправляет Bearer JWT</text>

  <line x1="268" y1="210" x2="328" y2="210" class="line-blue" marker-end="url(#arrowBlue)"/>

  <rect x="332" y="110" width="290" height="200" rx="6" class="box-accent"/>
  <text x="477" y="142" text-anchor="middle" class="mono-blue">API GATEWAY + IDP</text>
  <rect x="354" y="160" width="246" height="62" class="box"/>
  <text x="477" y="186" text-anchor="middle" class="mono-bold">Проверка JWT по JWKS</text>
  <text x="477" y="206" text-anchor="middle" class="label">Строгий whitelist alg (EdDSA/RS256)</text>
  <rect x="354" y="234" width="246" height="56" class="box-dark"/>
  <text x="477" y="260" text-anchor="middle" class="mono">CrossOriginProtection (1.25+)</text>
  <text x="477" y="278" text-anchor="middle" class="label">Защита от CSRF по Sec-Fetch-Site</text>

  <line x1="622" y1="210" x2="682" y2="210" class="line-orange" marker-end="url(#arrowOrange)"/>
  <text x="652" y="196" text-anchor="middle" class="mono-orange">mTLS</text>

  <rect x="686" y="110" width="306" height="200" rx="6" class="box-warm"/>
  <text x="839" y="142" text-anchor="middle" class="mono-orange">ВНУТРЕННИЙ СЕРВИС GO</text>
  <rect x="708" y="160" width="262" height="62" class="box"/>
  <text x="839" y="186" text-anchor="middle" class="mono-bold">Взаимный TLS 1.3 (mTLS)</text>
  <text x="839" y="206" text-anchor="middle" class="label">Оба сервиса проверяют X.509 СА</text>
  <rect x="708" y="234" width="262" height="56" class="box-dark"/>
  <text x="839" y="260" text-anchor="middle" class="mono">regexp RE2 = иммунитет ReDoS</text>
  <text x="839" y="278" text-anchor="middle" class="label">Линейное время O(n) на любой вход</text>

  <rect x="48" y="336" width="944" height="86" rx="6" class="box-dark"/>
  <text x="520" y="366" text-anchor="middle" class="mono-bold">ГЛАВНЫЕ ЛОВУШКИ JWT И АВТОРИЗАЦИИ НА ИНТЕРВЬЮ</text>
  <text x="520" y="392" text-anchor="middle" class="sub">Отсутствие проверки alg=none / aud / iss, хранение секретов в payload (JWT подписан, не зашифрован) и невозможность мгновенно отозвать токен без deny-list</text>
''',
    },

    # --- МОДУЛЬ 6 (4 схемы) ---
    {
        "dir": "sources/6. Senior — Go Runtime, планировщик GMP, GC и модель памяти",
        "filename": "gmp-scheduler-work-stealing.svg",
        "w": 1040, "h": 460,
        "title": "ПЛАНИРОВЩИК GMP: LRQ, GRQ, WORK STEALING И SYSCALL HANDOFF",
        "subtitle": "Как Go удерживает ядра CPU занятыми при блокировках и перекосах очереди задач",
        "caption": "Архитектура планировщика GMP: локальные очереди P (LRQ), глобальная очередь GRQ, кража работы и отдача P при syscall",
        "alt": "Диаграмма планировщика GMP с G, M, P, локальными очередями, GRQ и sysmon",
        "body": '''
  <rect x="44" y="102" width="290" height="225" rx="6" class="box-accent"/>
  <text x="189" y="132" text-anchor="middle" class="mono-blue">ПРОЦЕССОР P0 (GOMAXPROCS)</text>
  <rect x="66" y="150" width="246" height="52" class="box"/>
  <text x="189" y="176" text-anchor="middle" class="mono-bold">M0 (поток ОС) ↔ G_run</text>
  <text x="189" y="194" text-anchor="middle" class="label">выполняет горутину</text>
  <rect x="66" y="214" width="246" height="92" class="box-dark"/>
  <text x="189" y="240" text-anchor="middle" class="mono-bold">LRQ0 (до 256 G, lock-free)</text>
  <text x="189" y="264" text-anchor="middle" class="mono-sm">[G1] [G2] [G3] ...</text>
  <text x="189" y="288" text-anchor="middle" class="label">+ runnext (горячий слот)</text>

  <rect x="374" y="102" width="290" height="225" rx="6" class="box"/>
  <text x="519" y="132" text-anchor="middle" class="mono-bold">ГЛОБАЛЬНАЯ ОЧЕРЕДЬ + SYSMON</text>
  <rect x="396" y="150" width="246" height="72" class="box-dark"/>
  <text x="519" y="178" text-anchor="middle" class="mono-bold">GRQ (под sched.lock)</text>
  <text x="519" y="200" text-anchor="middle" class="label">Проверяется каждые 61 тиков P</text>
  <rect x="396" y="236" width="246" height="72" class="box-warm"/>
  <text x="519" y="264" text-anchor="middle" class="mono-orange">sysmon (без P)</text>
  <text x="519" y="286" text-anchor="middle" class="label">Прерывает G &gt; 10 мс (SIGURG)</text>

  <rect x="704" y="102" width="290" height="225" rx="6" class="box-warm"/>
  <text x="849" y="132" text-anchor="middle" class="mono-orange">SYSCALL HANDOFF + STEALING</text>
  <rect x="726" y="150" width="246" height="72" class="box"/>
  <text x="849" y="176" text-anchor="middle" class="mono-bold">Блокирующий syscall / CGO</text>
  <text x="849" y="198" text-anchor="middle" class="label">M1 засыпает с G; P1 уходит к M2</text>
  <rect x="726" y="236" width="246" height="72" class="box-accent"/>
  <text x="849" y="264" text-anchor="middle" class="mono-blue">Work Stealing</text>
  <text x="849" y="286" text-anchor="middle" class="label">Пустой P крадёт половину LRQ соседа</text>

  <line x1="312" y1="260" x2="394" y2="188" class="line-dash" marker-end="url(#arrow)"/>
  <line x1="664" y1="272" x2="724" y2="272" class="line-blue" marker-end="url(#arrowBlue)"/>

  <rect x="44" y="346" width="950" height="78" rx="6" class="box-dark"/>
  <text x="519" y="376" text-anchor="middle" class="mono-bold">NETPOLLER ОБХОДИТ БЛОКИРОВКУ ПОТОКА ОС</text>
  <text x="519" y="400" text-anchor="middle" class="sub">Сетевые сокеты переводятся в non-blocking epoll: горутина паркуется в netpoller, а M и P сразу берут следующую G</text>
''',
    },
    {
        "dir": "sources/6. Senior — Go Runtime, планировщик GMP, GC и модель памяти",
        "filename": "tricolor-gc-write-barrier.svg",
        "w": 1040, "h": 460,
        "title": "ТРИКОЛОРНЫЙ СБОРЩИК МУСОРА, HYBRID WRITE BARRIER И GOGC/GOMEMLIMIT",
        "subtitle": "Почему разметка идёт конкурентно с мутатором и как барьер записи не даёт потерять живой объект",
        "caption": "Триколорная разметка (White, Grey, Black), Hybrid Write Barrier и формула цели кучи GOGC/GOMEMLIMIT",
        "alt": "Схема триколорной разметки GC Go, Hybrid Write Barrier и формулы порога кучи",
        "body": '''
  <rect x="48" y="102" width="285" height="225" rx="6" class="box"/>
  <text x="190" y="132" text-anchor="middle" class="mono-bold">ТРИ МНОЖЕСТВА ОБЪЕКТОВ</text>
  <rect x="70" y="150" width="240" height="48" class="box"/>
  <text x="190" y="179" text-anchor="middle" class="mono">WHITE: кандидаты на удаление</text>
  <rect x="70" y="208" width="240" height="48" class="box-dark"/>
  <text x="190" y="237" text-anchor="middle" class="mono-blue">GREY: помечены, поля в очереди</text>
  <rect x="70" y="266" width="240" height="48" class="box-accent"/>
  <text x="190" y="295" text-anchor="middle" class="mono-bold">BLACK: живые, ссылок на white нет</text>

  <rect x="366" y="102" width="320" height="225" rx="6" class="box-warm"/>
  <text x="526" y="132" text-anchor="middle" class="mono-orange">HYBRID WRITE BARRIER (GO 1.8+)</text>
  <rect x="388" y="150" width="276" height="72" class="box"/>
  <text x="526" y="176" text-anchor="middle" class="mono-bold">Только при записи в кучу *slot = ptr</text>
  <text x="526" y="198" text-anchor="middle" class="label">Красит старый *slot и новый ptr в Grey</text>
  <rect x="388" y="236" width="276" height="74" class="box-dark"/>
  <text x="526" y="262" text-anchor="middle" class="mono">Стеки не пересканируются в конце</text>
  <text x="526" y="284" text-anchor="middle" class="label">Два коротких STW (&lt; 1 мс): MarkSetup + Term</text>

  <rect x="718" y="102" width="274" height="225" rx="6" class="box-accent"/>
  <text x="855" y="132" text-anchor="middle" class="mono-blue">УПРАВЛЕНИЕ ПОРОГОМ</text>
  <rect x="738" y="150" width="234" height="74" class="box"/>
  <text x="855" y="178" text-anchor="middle" class="mono-bold">Goal = Live * (1 + GOGC/100)</text>
  <text x="855" y="202" text-anchor="middle" class="label">GOGC=100 → удвоение живой кучи</text>
  <rect x="738" y="236" width="234" height="74" class="box-dark"/>
  <text x="855" y="262" text-anchor="middle" class="mono-blue">GOMEMLIMIT (мягкий потолок)</text>
  <text x="855" y="284" text-anchor="middle" class="label">Ограничен 50% CPU на GC против thrashing</text>

  <rect x="48" y="346" width="944" height="78" rx="6" class="box-dark"/>
  <text x="520" y="376" text-anchor="middle" class="mono-bold">GO 1.26+: GREEN TEA GC СНИЖАЕТ ПРОМАХИ КЭША НА ФАЗЕ MARK</text>
  <text x="520" y="400" text-anchor="middle" class="sub">Накопление помеченных объектов по 8-КБ спанам (marks/scans биты) превращает случайные скачки по RAM в линейное чтение</text>
''',
    },
    {
        "dir": "sources/6. Senior — Go Runtime, планировщик GMP, GC и модель памяти",
        "filename": "go-allocator-mcache-mheap.svg",
        "w": 1040, "h": 460,
        "title": "АЛЛОКАТОР ПАМЯТИ GO: MCACHE, MCENTRAL И MHEAP",
        "subtitle": "Трёхуровневая иерархия в духе TCMalloc, исключающая глобальную блокировку на малых объектах",
        "caption": "Трёхуровневый аллокатор памяти Go: lock-free mcache у каждого P, mcentral по классам размеров и общий mheap",
        "alt": "Схема аллокатора Go: tiny/small через mcache, mcentral и large > 32 КБ напрямую в mheap",
        "body": '''
  <rect x="48" y="106" width="265" height="190" rx="6" class="box-accent"/>
  <text x="180" y="136" text-anchor="middle" class="mono-blue">УРОВЕНЬ 1: MCACHE (НА P)</text>
  <rect x="68" y="156" width="225" height="58" class="box"/>
  <text x="180" y="182" text-anchor="middle" class="mono-bold">0 БЛОКИРОВОК (Lock-Free)</text>
  <text x="180" y="202" text-anchor="middle" class="label">Спаны по 67 классам размеров</text>
  <rect x="68" y="226" width="225" height="52" class="box-dark"/>
  <text x="180" y="252" text-anchor="middle" class="mono">tiny (&lt;16B noscan) · small (≤32KB)</text>

  <line x1="313" y1="201" x2="368" y2="201" class="line-blue" marker-end="url(#arrowBlue)"/>
  <text x="340" y="188" text-anchor="middle" class="mono-sm">пуст</text>

  <rect x="372" y="106" width="285" height="190" rx="6" class="box"/>
  <text x="514" y="136" text-anchor="middle" class="mono-bold">УРОВЕНЬ 2: MCENTRAL</text>
  <rect x="394" y="156" width="241" height="58" class="box-dark"/>
  <text x="514" y="182" text-anchor="middle" class="mono">Общий список спанов</text>
  <text x="514" y="202" text-anchor="middle" class="label">Свой lock на каждый класс размера</text>
  <rect x="394" y="226" width="241" height="52" class="box-accent"/>
  <text x="514" y="252" text-anchor="middle" class="mono-blue">Разделение: scan vs noscan</text>

  <line x1="657" y1="201" x2="712" y2="201" class="line-orange" marker-end="url(#arrowOrange)"/>
  <text x="684" y="188" text-anchor="middle" class="mono-sm">запрос</text>

  <rect x="716" y="106" width="276" height="190" rx="6" class="box-warm"/>
  <text x="854" y="136" text-anchor="middle" class="mono-orange">УРОВЕНЬ 3: MHEAP + ОС</text>
  <rect x="738" y="156" width="232" height="58" class="box"/>
  <text x="854" y="182" text-anchor="middle" class="mono-bold">Крупные объекты (&gt; 32 КБ)</text>
  <text x="854" y="202" text-anchor="middle" class="label">Идут сразу в mheap минуя mcache</text>
  <rect x="738" y="226" width="232" height="52" class="box-dark"/>
  <text x="854" y="252" text-anchor="middle" class="mono">mmap у Linux · madvise(MADV_DONTNEED)</text>

  <rect x="48" y="322" width="944" height="102" rx="6" class="box-dark"/>
  <text x="520" y="354" text-anchor="middle" class="mono-bold">ПОЧЕМУ В GO НЕТ ФРАГМЕНТАЦИИ ОТ МЕЛКИХ ОБЪЕКТОВ И КОМПАКТИФИКАЦИИ</text>
  <text x="520" y="380" text-anchor="middle" class="sub">Фиксированные классы размеров (8, 16, 32...) и разнесение scan/noscan позволяют быстро находить свободные слоты битовой картой</text>
  <text x="520" y="404" text-anchor="middle" class="label">В Go 1.27 добавлен специализированный быстрый путь malloc для малых размеров (SizeSpecializedMalloc)</text>
''',
    },
    {
        "dir": "sources/6. Senior — Go Runtime, планировщик GMP, GC и модель памяти",
        "filename": "happens-before-and-epoll.svg",
        "w": 1040, "h": 460,
        "title": "МОДЕЛЬ ПАМЯТИ GO (HAPPENS-BEFORE) И NETPOLLER НА EPOLL",
        "subtitle": "Порядок видимости записей между горутинами и неблокирующее мультиплексирование сокетов",
        "caption": "Граф отношения happens-before для каналов/sync.Once/WaitGroup и цикл работы epoll Edge-Triggered в Go Netpoller",
        "alt": "Схема гарантий happens-before в Go Memory Model и механизма epoll Edge-Triggered",
        "body": '''
  <rect x="48" y="102" width="445" height="232" rx="6" class="box-accent"/>
  <text x="270" y="132" text-anchor="middle" class="mono-blue">ГАРАНТИИ HAPPENS-BEFORE (GO MEMORY MODEL)</text>
  <rect x="72" y="152" width="397" height="40" class="box"/>
  <text x="270" y="177" text-anchor="middle" class="mono-sm">go f() → начало f() · send в канал → завершение recv</text>
  <rect x="72" y="200" width="397" height="40" class="box"/>
  <text x="270" y="225" text-anchor="middle" class="mono-sm">close(ch) → recv zero value · Unlock → следующий Lock</text>
  <rect x="72" y="248" width="397" height="40" class="box"/>
  <text x="270" y="273" text-anchor="middle" class="mono-sm">Once.Do(f) → возврат всех вызовов Once.Do</text>
  <text x="270" y="314" text-anchor="middle" class="label">Несинхронизированные гонки на разных ядрах видят устаревший кэш</text>

  <rect x="526" y="102" width="466" height="232" rx="6" class="box-warm"/>
  <text x="759" y="132" text-anchor="middle" class="mono-orange">NETPOLLER НА LINUX (EPOLL EDGE-TRIGGERED)</text>
  <rect x="550" y="152" width="418" height="52" class="box"/>
  <text x="759" y="176" text-anchor="middle" class="mono-bold">1. Сокет в O_NONBLOCK + epoll_ctl(EPOLLET)</text>
  <text x="759" y="194" text-anchor="middle" class="label">EAGAIN → горутина паркуется без блокировки потока M</text>
  <rect x="550" y="214" width="418" height="52" class="box-dark"/>
  <text x="759" y="238" text-anchor="middle" class="mono-bold">2. epoll_wait(timeout=0) в findRunnable / sysmon</text>
  <text x="759" y="256" text-anchor="middle" class="label">Ядро отдаёт готовые FD → netpoller будит G (goready)</text>
  <text x="759" y="298" text-anchor="middle" class="label">Нет 100 000 потоков ОС на 100 000 открытых соединений</text>

  <rect x="48" y="352" width="944" height="72" rx="6" class="box-dark"/>
  <text x="520" y="382" text-anchor="middle" class="mono-bold">ПОЧЕМУ В СТЕКЕ ТРЕЙБЕРА НА КУЧЕ GO НЕТ НАИВНОЙ ПРОБЛЕМЫ ABA</text>
  <text x="520" y="406" text-anchor="middle" class="sub">GC не переиспользует адрес узла, пока на него есть ссылка в горутине (ABA возвращается только с ручным sync.Pool)</text>
''',
    },

    # --- МОДУЛЬ 7 (3 схемы) ---
    {
        "dir": "sources/7. Senior — System Design, распределённые системы и Highload",
        "filename": "highload-system-design-blueprint.svg",
        "w": 1040, "h": 460,
        "title": "ЭТАЛОННЫЙ СКЕЛЕТ HIGHLOAD SYSTEM DESIGN НА ИНТЕРВЬЮ",
        "subtitle": "Многослойный поток запроса от Edge/CDN и API Gateway до шардированной БД и асинхронных воркеров",
        "caption": "Эталонная архитектура Highload-системы: CDN, L4/L7 балансировка, кэш с singleflight, шардирование БД и брокер",
        "alt": "Архитектурная схема Highload-системы от CDN и API Gateway до Redis, шардов БД и Kafka",
        "body": '''
  <rect x="40" y="135" width="140" height="125" rx="6" class="box-dark"/>
  <text x="110" y="176" text-anchor="middle" class="mono-bold">CDN / Edge</text>
  <text x="110" y="200" text-anchor="middle" class="label">Статика + TLS</text>
  <text x="110" y="220" text-anchor="middle" class="label">Anycast / WAF</text>

  <line x1="180" y1="197" x2="215" y2="197" class="line" marker-end="url(#arrow)"/>

  <rect x="219" y="135" width="165" height="125" rx="6" class="box-accent"/>
  <text x="301" y="170" text-anchor="middle" class="mono-blue">L4/L7 LB + Gateway</text>
  <text x="301" y="194" text-anchor="middle" class="label">Rate Limiter</text>
  <text x="301" y="214" text-anchor="middle" class="label">Auth / Load Shed</text>

  <line x1="384" y1="197" x2="419" y2="197" class="line-blue" marker-end="url(#arrowBlue)"/>

  <rect x="423" y="110" width="215" height="175" rx="6" class="box"/>
  <text x="530" y="140" text-anchor="middle" class="mono-bold">Stateless Go-сервисы</text>
  <rect x="443" y="156" width="175" height="48" class="box-dark"/>
  <text x="530" y="185" text-anchor="middle" class="mono-sm">Singleflight + Breaker</text>
  <rect x="443" y="214" width="175" height="48" class="box-warm"/>
  <text x="530" y="243" text-anchor="middle" class="mono-sm">Idempotency + Outbox</text>

  <line x1="638" y1="150" x2="698" y2="132" class="line-blue" marker-end="url(#arrowBlue)"/>
  <line x1="638" y1="198" x2="698" y2="212" class="line-blue" marker-end="url(#arrowBlue)"/>
  <line x1="638" y1="248" x2="698" y2="292" class="line-orange" marker-end="url(#arrowOrange)"/>

  <rect x="702" y="96" width="290" height="66" rx="6" class="box-accent"/>
  <text x="847" y="124" text-anchor="middle" class="mono-blue">Redis Cluster (Cache-Aside)</text>
  <text x="847" y="146" text-anchor="middle" class="label">TTL + Jitter, защита от Stampede</text>

  <rect x="702" y="176" width="290" height="72" rx="6" class="box"/>
  <text x="847" y="205" text-anchor="middle" class="mono-bold">PostgreSQL (Шарды + Реплики)</text>
  <text x="847" y="228" text-anchor="middle" class="label">Consistent Hash / Read-Write Split</text>

  <rect x="702" y="262" width="290" height="66" rx="6" class="box-warm"/>
  <text x="847" y="290" text-anchor="middle" class="mono-orange">Kafka → Аналитика / Антифрод</text>
  <text x="847" y="312" text-anchor="middle" class="label">ClickHouse / Flink / Воркеры уведомлений</text>

  <rect x="40" y="348" width="952" height="76" rx="6" class="box-dark"/>
  <text x="516" y="378" text-anchor="middle" class="mono-bold">ПОРЯДОК ШАГОВ НА СЕКЦИИ: 1. FR/NFR → 2. CAPACITY → 3. API/ДАННЫЕ → 4. HIGH-LEVEL → 5. УЗКИЕ МЕСТА</text>
  <text x="516" y="402" text-anchor="middle" class="sub">Всегда считайте пиковый RPS (2–3x от среднего) и объём данных за 3–5 лет до выбора хранилища</text>
''',
    },
    {
        "dir": "sources/7. Senior — System Design, распределённые системы и Highload",
        "filename": "rate-limiting-algorithms-compare.svg",
        "w": 1040, "h": 460,
        "title": "СРАВНЕНИЕ АЛГОРИТМОВ RATE LIMITING НА ГРАНИЦЕ ОКНА",
        "subtitle": "Почему Fixed Window пропускает двойной всплеск на стыке минут и как работают Token Bucket и Sliding Window",
        "caption": "Сравнение 4 алгоритмов Rate Limiting: Fixed Window, Sliding Window Counter, Token Bucket и Leaky Bucket",
        "alt": "Графическое сравнение алгоритмов Rate Limiting и двойного всплеска Fixed Window на границе минуты",
        "body": '''
  <rect x="48" y="102" width="445" height="150" rx="6" class="box-warm"/>
  <text x="270" y="130" text-anchor="middle" class="mono-orange">1. FIXED WINDOW (ГРАНИЧНЫЙ ВСПЛЕСК 2X)</text>
  <rect x="74" y="150" width="185" height="60" class="box"/>
  <text x="166" y="176" text-anchor="middle" class="mono-sm">00:59 → 100 req</text>
  <text x="166" y="196" text-anchor="middle" class="label">в конце минуты 1</text>
  <rect x="279" y="150" width="185" height="60" class="box"/>
  <text x="371" y="176" text-anchor="middle" class="mono-sm">01:00 → 100 req</text>
  <text x="371" y="196" text-anchor="middle" class="label">в начале минуты 2</text>
  <text x="270" y="234" text-anchor="middle" class="mono-orange">Итог: 200 запросов за 2 секунды при лимите 100/мин</text>

  <rect x="526" y="102" width="466" height="150" rx="6" class="box-accent"/>
  <text x="759" y="130" text-anchor="middle" class="mono-blue">2. SLIDING WINDOW COUNTER (ГИБРИД REDIS)</text>
  <rect x="550" y="150" width="418" height="60" class="box"/>
  <text x="759" y="176" text-anchor="middle" class="mono-bold">est = prev * (1 - elapsed/window) + curr</text>
  <text x="759" y="196" text-anchor="middle" class="label">Всего 2 счётчика на пользователя (O(1) памяти, атомарный Lua)</text>
  <text x="759" y="234" text-anchor="middle" class="mono-blue">Сглаживает границу без хранения миллиона таймстемпов</text>

  <rect x="48" y="268" width="445" height="154" rx="6" class="box"/>
  <text x="270" y="298" text-anchor="middle" class="mono-bold">3. TOKEN BUCKET (ДОПУСКАЕТ BURST)</text>
  <text x="270" y="328" text-anchor="middle" class="label">Ведро ёмкостью B пополняется со скоростью R токенов/сек</text>
  <text x="270" y="352" text-anchor="middle" class="label">Пропускает короткие всплески в пределах B</text>
  <text x="270" y="388" text-anchor="middle" class="mono-sm">Хранит только (tokens, lastUpdate) — 16 байт на ключ</text>

  <rect x="526" y="268" width="466" height="154" rx="6" class="box-dark"/>
  <text x="759" y="298" text-anchor="middle" class="mono-bold">4. LEAKY BUCKET (РОВНЫЙ ВЫХОДНОЙ ПОТОК)</text>
  <text x="759" y="328" text-anchor="middle" class="label">Очередь FIFO «протекает» строго по расписанию с rate R</text>
  <text x="759" y="352" text-anchor="middle" class="label">Защищает хрупкий downstream от любых всплесков</text>
  <text x="759" y="388" text-anchor="middle" class="mono-sm">Цена: добавляет задержку ожидания в очереди</text>
''',
    },
    {
        "dir": "sources/7. Senior — System Design, распределённые системы и Highload",
        "filename": "saga-vs-2pc-and-fencing.svg",
        "w": 1040, "h": 460,
        "title": "SAGA ПРОТИВ 2PC И FENCING TOKENS ПРОТИВ SPLIT-BRAIN",
        "subtitle": "Почему в микросервисах выбирают компенсации Saga, а распределённую блокировку страхуют монотонным токеном",
        "caption": "Сравнение блокирующего 2PC с асинхронной Saga и схема защиты хранилища через Fencing Tokens при паузе GC",
        "alt": "Схема Saga с компенсациями против 2PC и защита от зомби-процесса с помощью Fencing Token",
        "body": '''
  <rect x="48" y="102" width="445" height="145" rx="6" class="box-dark"/>
  <text x="270" y="130" text-anchor="middle" class="mono-bold">2PC vs SAGA (ОРКЕСТРАЦИЯ)</text>
  <text x="270" y="160" text-anchor="middle" class="label">2PC: Prepare → блокирует ресурсы на время сети; падение</text>
  <text x="270" y="180" text-anchor="middle" class="label">координатора оставляет участников в подвешенном состоянии</text>
  <text x="270" y="214" text-anchor="middle" class="mono-blue">Saga: локальные TX + явные компенсации при сбое шага N</text>

  <rect x="526" y="102" width="466" height="145" rx="6" class="box"/>
  <text x="759" y="130" text-anchor="middle" class="mono-bold">ПОСЛЕДОВАТЕЛЬНОСТЬ КОМПЕНСАЦИЙ SAGA</text>
  <rect x="546" y="152" width="125" height="66" class="box-accent"/>
  <text x="608" y="182" text-anchor="middle" class="mono-sm">T1: Резерв</text>
  <text x="608" y="202" text-anchor="middle" class="mono-sm">C1: Снять</text>
  <line x1="671" y1="185" x2="695" y2="185" class="line-blue" marker-end="url(#arrowBlue)"/>
  <rect x="699" y="152" width="125" height="66" class="box-accent"/>
  <text x="761" y="182" text-anchor="middle" class="mono-sm">T2: Списать</text>
  <text x="761" y="202" text-anchor="middle" class="mono-sm">C2: Возврат</text>
  <line x1="824" y1="185" x2="848" y2="185" class="line-orange" marker-end="url(#arrowOrange)"/>
  <rect x="852" y="152" width="120" height="66" class="box-warm"/>
  <text x="912" y="182" text-anchor="middle" class="mono-orange">T3: Склад</text>
  <text x="912" y="202" text-anchor="middle" class="mono-orange">ERROR → C2, C1</text>

  <rect x="48" y="264" width="944" height="160" rx="6" class="box-warm"/>
  <text x="520" y="294" text-anchor="middle" class="mono-orange">ЗАЩИТА ОТ ЗОМБИ-КЛИЕНТА ПОСЛЕ ПАУЗЫ: FENCING TOKENS</text>
  <rect x="74" y="314" width="260" height="86" class="box"/>
  <text x="204" y="344" text-anchor="middle" class="mono-bold">Клиент A: Lock (token = 33)</text>
  <text x="204" y="366" text-anchor="middle" class="mono-orange">Пауза / долгий GC → lease истёк</text>
  <text x="204" y="386" text-anchor="middle" class="label">Просыпается и шлёт write(33)</text>
  <line x1="334" y1="357" x2="380" y2="357" class="line-orange" marker-end="url(#arrowOrange)"/>
  <rect x="384" y="314" width="265" height="86" class="box-accent"/>
  <text x="516" y="344" text-anchor="middle" class="mono-blue">Клиент B: Lock (token = 34)</text>
  <text x="516" y="366" text-anchor="middle" class="label">Пишет в Storage с token=34</text>
  <text x="516" y="386" text-anchor="middle" class="mono-sm">last_token = 34 сохранён</text>
  <line x1="649" y1="357" x2="695" y2="357" class="line-blue" marker-end="url(#arrowBlue)"/>
  <rect x="699" y="314" width="268" height="86" class="box-dark"/>
  <text x="833" y="344" text-anchor="middle" class="mono-bold">Storage проверяет token</text>
  <text x="833" y="366" text-anchor="middle" class="mono-orange">33 &lt; 34 → ОТКЛОНЕНО</text>
  <text x="833" y="386" text-anchor="middle" class="label">Данные спасены от перезаписи</text>
''',
    },

    # --- МОДУЛЬ 8 (2 схемы) ---
    {
        "dir": "sources/8. Эволюция Go 1.24–1.27 на собеседованиях",
        "filename": "synctest-virtual-clock-bubble.svg",
        "w": 1040, "h": 460,
        "title": "ПУЗЫРЬ TESTING/SYNCTEST И ВИРТУАЛЬНЫЕ ЧАСЫ (GO 1.25–1.27)",
        "subtitle": "Почему 30-минутный таймаут выполняется за микросекунды и без flaky-ошибок",
        "caption": "Модель изолированного пузыря testing/synctest: критерий durably blocked и скачок виртуальных часов",
        "alt": "Схема работы пузыря testing/synctest, условий durably blocked и продвижения виртуального времени",
        "body": '''
  <rect x="48" y="102" width="585" height="232" rx="6" class="box-accent"/>
  <text x="340" y="132" text-anchor="middle" class="mono-blue">ИЗОЛИРОВАННЫЙ ПУЗЫРЬ SYNCTEST.TEST(T, FN)</text>
  <rect x="74" y="152" width="245" height="80" class="box"/>
  <text x="196" y="180" text-anchor="middle" class="mono-bold">Виртуальные часы</text>
  <text x="196" y="202" text-anchor="middle" class="mono-sm">Старт: 2000-01-01T00:00:00Z</text>
  <text x="196" y="220" text-anchor="middle" class="label">Не зависят от нагрузки CI</text>
  <rect x="350" y="152" width="256" height="80" class="box-dark"/>
  <text x="478" y="180" text-anchor="middle" class="mono-bold">Привязанные примитивы</text>
  <text x="478" y="202" text-anchor="middle" class="label">chan, Timer, Ticker, WaitGroup</text>
  <text x="478" y="220" text-anchor="middle" class="label">net.Pipe() вместо loopback TCP</text>
  <rect x="74" y="248" width="532" height="68" class="box"/>
  <text x="340" y="276" text-anchor="middle" class="mono-blue">Когда ВСЕ горутины пузыря durably blocked:</text>
  <text x="340" y="298" text-anchor="middle" class="label">1) synctest.Wait() возвращает управление · 2) Иначе время прыгает к следующему таймеру</text>

  <rect x="660" y="102" width="332" height="232" rx="6" class="box-warm"/>
  <text x="826" y="132" text-anchor="middle" class="mono-orange">ЧТО НЕ DURABLY BLOCKED</text>
  <rect x="684" y="156" width="284" height="44" class="box"/>
  <text x="826" y="183" text-anchor="middle" class="mono-sm">sync.Mutex / sync.RWMutex</text>
  <rect x="684" y="210" width="284" height="44" class="box"/>
  <text x="826" y="237" text-anchor="middle" class="mono-sm">Сетевой I/O и системные вызовы</text>
  <rect x="684" y="264" width="284" height="48" class="box-dark"/>
  <text x="826" y="292" text-anchor="middle" class="label">Горутины, созданные ВНЕ пузыря</text>

  <rect x="48" y="352" width="944" height="72" rx="6" class="box-dark"/>
  <text x="520" y="382" text-anchor="middle" class="mono-bold">АВТОДЕТЕКЦИЯ УТЕЧЕК И ДЕДЛОКОВ</text>
  <text x="520" y="406" text-anchor="middle" class="sub">Если все горутины заблокированы навсегда без активных таймеров или не вышли после возврата fn — тест мгновенно паникует</text>
''',
    },
    {
        "dir": "sources/8. Эволюция Go 1.24–1.27 на собеседованиях",
        "filename": "greentea-gc-and-flight-recorder.svg",
        "w": 1040, "h": 460,
        "title": "GREEN TEA GC (1.26+) И FLIGHTRECORDER / GOROUTINELEAK (1.25–1.27)",
        "subtitle": "Ускорение разметки по спанам памяти и хирургическая наблюдаемость в продакшене",
        "caption": "Механика Green Tea GC (FIFO-очередь спанов и биты marks/scans) и кольцевой буфер runtime/trace.FlightRecorder",
        "alt": "Схема работы Green Tea GC по 8-КБ спанам и кольцевого буфера FlightRecorder",
        "body": '''
  <rect x="48" y="102" width="450" height="232" rx="6" class="box-accent"/>
  <text x="273" y="132" text-anchor="middle" class="mono-blue">GREEN TEA GC (SPAWN-BATCH MARKING)</text>
  <rect x="72" y="152" width="402" height="58" class="box"/>
  <text x="273" y="176" text-anchor="middle" class="mono-bold">1. Встречен указатель → бит в marks</text>
  <text x="273" y="196" text-anchor="middle" class="label">8-КБ спан добавляется в FIFO-очередь спанов</text>
  <line x1="273" y1="210" x2="273" y2="236" class="line-blue" marker-end="url(#arrowBlue)"/>
  <rect x="72" y="238" width="402" height="76" class="box-dark"/>
  <text x="273" y="264" text-anchor="middle" class="mono-bold">2. Воркер берёт весь спан целиком</text>
  <text x="273" y="286" text-anchor="middle" class="label">Разница (marks XOR scans) → линейный обход</text>
  <text x="273" y="304" text-anchor="middle" class="mono-sm">Выше L1/L2 locality, меньше cache misses</text>

  <rect x="526" y="102" width="466" height="232" rx="6" class="box-warm"/>
  <text x="759" y="132" text-anchor="middle" class="mono-orange">FLIGHTRECORDER + GOROUTINELEAK</text>
  <rect x="550" y="152" width="418" height="74" class="box"/>
  <text x="759" y="178" text-anchor="middle" class="mono-bold">runtime/trace.FlightRecorder (Go 1.25+)</text>
  <text x="759" y="200" text-anchor="middle" class="label">Кольцевой буфер в RAM (MinAge + MaxBytes)</text>
  <text x="759" y="218" text-anchor="middle" class="mono-sm">WriteTo(file) срабатывает только при сбое SLA</text>
  <rect x="550" y="238" width="418" height="76" class="box-dark"/>
  <text x="759" y="266" text-anchor="middle" class="mono-bold">pprof.Lookup("goroutineleak") (Go 1.27)</text>
  <text x="759" y="288" text-anchor="middle" class="label">Показывает только заблокированные горутины,</text>
  <text x="759" y="306" text-anchor="middle" class="label">чьи каналы недостижимы от корней GC</text>

  <rect x="48" y="352" width="944" height="72" rx="6" class="box"/>
  <text x="520" y="382" text-anchor="middle" class="mono-bold">ИТОГ ДЛЯ ПРОДАКШЕНА GO 1.27</text>
  <text x="520" y="406" text-anchor="middle" class="sub">Дешевле разметка GC + специализированный malloc + посмертный снимок спайка p99 без гигабайтных трейсов на диске</text>
''',
    },

    # --- МОДУЛЬ 9 (1 схема) ---
    {
        "dir": "sources/9. Практикум лайвкодинга — типовые задачи на Go",
        "filename": "livecoding-patterns-map.svg",
        "w": 1040, "h": 460,
        "title": "КАРТА ЗАДАЧ ЛАЙВКОДИНГА И ИХ КРИТИЧЕСКИХ ИНВАРИАНТОВ",
        "subtitle": "Десять типовых конструкций и главная точка отказа, которую проверяют под go test -race",
        "caption": "Сводная карта 10 задач лайвкодинга с ключевыми примитивами Go и типичными багами-ловушками",
        "alt": "Карта типовых задач лайвкодинга на Go: Worker Pool, Rate Limiter, LRU, Pub/Sub, Consistent Hash, Retry, CSV",
        "body": '''
  <rect x="44" y="102" width="300" height="150" rx="6" class="box-accent"/>
  <text x="194" y="130" text-anchor="middle" class="mono-blue">ПОТОКИ И СИНХРОНИЗАЦИЯ</text>
  <text x="194" y="160" text-anchor="middle" class="mono-sm">Worker Pool → close(jobs) 1 раз</text>
  <text x="194" y="186" text-anchor="middle" class="mono-sm">Fan-In / Or → select + ctx.Done()</text>
  <text x="194" y="212" text-anchor="middle" class="mono-sm">MapReduce → len &lt; NumCPU</text>
  <text x="194" y="236" text-anchor="middle" class="mono-sm">Singleflight → defer wg.Done()</text>

  <rect x="370" y="102" width="300" height="150" rx="6" class="box"/>
  <text x="520" y="130" text-anchor="middle" class="mono-bold">КЭШИ И БАЛАНСИРОВКА</text>
  <text x="520" y="160" text-anchor="middle" class="mono-sm">LRU → Mutex (не RLock!) + cap &gt; 0</text>
  <text x="520" y="186" text-anchor="middle" class="mono-sm">weak.Pointer → + AddCleanup</text>
  <text x="520" y="212" text-anchor="middle" class="mono-sm">TTL Cache → Ticker.Stop() в Close</text>
  <text x="520" y="236" text-anchor="middle" class="mono-sm">Consistent Hash → len(ring)==0</text>

  <rect x="696" y="102" width="300" height="150" rx="6" class="box-warm"/>
  <text x="846" y="130" text-anchor="middle" class="mono-orange">ТРАФИК, БРОКЕРЫ И I/O</text>
  <text x="846" y="160" text-anchor="middle" class="mono-sm">TokenBucket → init lastUpdate</text>
  <text x="846" y="186" text-anchor="middle" class="mono-sm">Pub/Sub → неблокирующий select</text>
  <text x="846" y="212" text-anchor="middle" class="mono-sm">Retry+Breaker → Full Jitter + probe</text>
  <text x="846" y="236" text-anchor="middle" class="mono-sm">CSV → копируй до отправки в chan</text>

  <rect x="44" y="274" width="952" height="148" rx="6" class="box-dark"/>
  <text x="520" y="308" text-anchor="middle" class="mono-bold">АЛГОРИТМ ПРОХОЖДЕНИЯ ЛАЙВКОДИНГА ЗА 20 МИНУТ</text>
  <text x="520" y="338" text-anchor="middle" class="sub">1. Уточнить сигнатуры и краевые входы (0–2 мин) → 2. Проговорить модель синхронизации (2–5 мин)</text>
  <text x="520" y="366" text-anchor="middle" class="sub">3. Написать чистый код с ctx.Done() (5–15 мин) → 4. Прогнать тесты на пустой вход, отмену и -race (15–20 мин)</text>
  <text x="520" y="396" text-anchor="middle" class="mono-blue">Все 10 эталонных решений Модуля 9 проверены командой go test -race -count=1</text>
''',
    },

    # --- МОДУЛЬ 10 (1 схема) ---
    {
        "dir": "sources/10. Staff — Архитектурное лидерство, поведенческое интервью и финальный чеклист",
        "filename": "tail-latency-1m-rps-and-zdm.svg",
        "w": 1040, "h": 460,
        "title": "STAFF-ИНЖЕНЕРИЯ: БЮДЖЕТ P99 (100→10 МС) И ZERO-DOWNTIME MIGRATION",
        "subtitle": "Откуда берётся длинный хвост задержек на 1M RPS и как менять схему БД без остановки трафика",
        "caption": "Декомпозиция хвоста задержек p99 (от 100 к 10 мс) и 4 шага безопасной миграции Expand-and-Contract",
        "alt": "Схема снижения p99 latency и пошагового паттерна Expand-and-Contract для Zero-Downtime миграций",
        "body": '''
  <rect x="48" y="102" width="944" height="146" rx="6" class="box-accent"/>
  <text x="520" y="130" text-anchor="middle" class="mono-blue">ДЕКОМПОЗИЦИЯ TAIL LATENCY: ПОЧЕМУ P99 РАСТЁТ В 10X ПРИ FAN-OUT</text>
  <rect x="74" y="150" width="205" height="76" class="box"/>
  <text x="176" y="178" text-anchor="middle" class="mono-bold">1. Очереди и GC</text>
  <text x="176" y="200" text-anchor="middle" class="label">Zero-GC + Load Shedding</text>
  <line x1="279" y1="188" x2="310" y2="188" class="line-blue" marker-end="url(#arrowBlue)"/>
  <rect x="314" y="150" width="205" height="76" class="box"/>
  <text x="416" y="178" text-anchor="middle" class="mono-bold">2. Hedged Requests</text>
  <text x="416" y="200" text-anchor="middle" class="label">Повтор по p95 с бюджетом</text>
  <line x1="519" y1="188" x2="550" y2="188" class="line-blue" marker-end="url(#arrowBlue)"/>
  <rect x="554" y="150" width="205" height="76" class="box"/>
  <text x="656" y="178" text-anchor="middle" class="mono-bold">3. Batching &amp; Sharding</text>
  <text x="656" y="200" text-anchor="middle" class="label">Меньше syscall и lock</text>
  <line x1="759" y1="188" x2="790" y2="188" class="line-orange" marker-end="url(#arrowOrange)"/>
  <rect x="794" y="150" width="174" height="76" class="box-warm"/>
  <text x="881" y="178" text-anchor="middle" class="mono-orange">p99 ≤ 10 мс</text>
  <text x="881" y="200" text-anchor="middle" class="label">При 1M RPS</text>

  <rect x="48" y="266" width="944" height="158" rx="6" class="box-dark"/>
  <text x="520" y="294" text-anchor="middle" class="mono-bold">ZERO-DOWNTIME MIGRATION: EXPAND-AND-CONTRACT (4 РЕЛИЗА)</text>
  <rect x="74" y="316" width="205" height="86" class="box"/>
  <text x="176" y="346" text-anchor="middle" class="mono-bold">1. Expand (DDL)</text>
  <text x="176" y="370" text-anchor="middle" class="label">Новое поле NULLable</text>
  <text x="176" y="388" text-anchor="middle" class="label">без ACCESS EXCLUSIVE lock</text>
  <line x1="279" y1="359" x2="310" y2="359" class="line" marker-end="url(#arrow)"/>
  <rect x="314" y="316" width="205" height="86" class="box-accent"/>
  <text x="416" y="346" text-anchor="middle" class="mono-blue">2. Dual-Write + Backfill</text>
  <text x="416" y="370" text-anchor="middle" class="label">Код пишет в оба поля</text>
  <text x="416" y="388" text-anchor="middle" class="label">Доливка батчами по PK</text>
  <line x1="519" y1="359" x2="550" y2="359" class="line-blue" marker-end="url(#arrowBlue)"/>
  <rect x="554" y="316" width="205" height="86" class="box"/>
  <text x="656" y="346" text-anchor="middle" class="mono-bold">3. Switch Read</text>
  <text x="656" y="370" text-anchor="middle" class="label">Canary чтение из нового</text>
  <text x="656" y="388" text-anchor="middle" class="label">Сверка diff-метрик</text>
  <line x1="759" y1="359" x2="790" y2="359" class="line-orange" marker-end="url(#arrowOrange)"/>
  <rect x="794" y="316" width="174" height="86" class="box-warm"/>
  <text x="881" y="346" text-anchor="middle" class="mono-orange">4. Contract</text>
  <text x="881" y="370" text-anchor="middle" class="label">Удаление старой колонки</text>
  <text x="881" y="388" text-anchor="middle" class="label">после отката-окна</text>
''',
    },
]


def main() -> int:
    for item in DIAGRAMS:
        mod_dir = os.path.join(ROOT, item["dir"])
        if not os.path.isdir(mod_dir):
            print(f"SKIP (нет каталога пока): {item['dir']}")
            continue
        media_dir = os.path.join(mod_dir, "media")
        os.makedirs(media_dir, exist_ok=True)
        svg_path = os.path.join(media_dir, item["filename"])
        svg_text = wrap_svg(item["w"], item["h"], item["title"], item["subtitle"], item["body"])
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
        comments = [f"Техническая SVG-схема Тома 7 ({item['w']}×{item['h']})"]
        write_credits(credits_path, item["filename"], credits_block(item["filename"], entry, comments))
        load_credits(credits_path)
        kb = os.path.getsize(svg_path) / 1024
        print(f"OK -> {os.path.relpath(svg_path, ROOT)} ({kb:.1f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
