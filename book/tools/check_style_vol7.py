#!/usr/bin/env python3
"""
Автолинтер стиля, структуры, грейдов, KaTeX-безопасности и упражнений для Тома 7 (`go-textbook-v2-vol7`).

Использование:
    python3 book/tools/check_style_vol7.py sources
    python3 book/tools/check_style_vol7.py "sources/2. Junior — ..."
"""

import os
import re
import sys

AI_CLICHES = [
    r"в современном мире",
    r"в современном быстро меняющемся мире",
    r"в эпоху высоконагруженных",
    r"важно понимать,\s*что",
    r"стоит отметить,\s*что",
    r"давайте погрузимся",
    r"не секрет,\s*что",
    r"подводя итог",
    r"итак,\s*в этом уроке",
    r"итак,\s*мы рассмотрели",
    r"как известно,\s*в",
    r"добро пожаловать в удивительный мир",
]

ROLEPLAY_PATTERNS = [
    r"\bмы с кеном\b",
    r"\bв моей практике\b",
    r"\bя помню\b",
    r"\bкогда я работал в bell labs\b",
    r"\bмы с деннисом\b",
]

MECH_SYMP_PATTERN = re.compile(
    r"mechanical sympathy|механическ\w+\s+сочувств\w*|механическ\w+\s+симпати\w*",
    re.I,
)

# Голые параметры $1, $2... вне кода и LaTeX
BARE_PG_PARAM_RE = re.compile(r"(?<![\\A-Za-z0-9_])\$[1-9][0-9]*(?!\s*\\)")

# Запрещённые игрушечные идентификаторы в примерах кода Go
FOO_BAR_RE = re.compile(r"\b(foo|bar|baz|MyStruct|DoSomething)\b")

# Устаревшие API, которые не должны использоваться как норма (допускаются лишь в сравнении с пометкой deprecated/устарел)
LEGACY_API_RE = re.compile(r"\bio/ioutil\b")

# Допустимые грейдовые метки карточки
GRADE_BADGE_RE = re.compile(
    r"\*\*Грейд:\*\*\s*`\[(Junior|Middle|Senior|Staff|Junior/Middle|Middle/Senior|Senior/Staff|Middle–Staff|Junior–Senior|Junior–Middle|Все грейды)\]`"
)

# Межтомная отсылка
CROSS_VOL_RE = re.compile(r"Том[аеу]?\s+[1-6]\b")


def strip_fences_and_inline_code(text: str) -> str:
    """Удаляет fenced code blocks (в т. ч. внутри цитат/спойлеров `> `) и inline code."""
    out_lines = []
    in_fence = False
    fence_marker = ""
    fence_len = 0
    for line in text.splitlines():
        unquoted = re.sub(r"^(?:\s*>\s*)+", "", line)
        stripped = unquoted.lstrip()
        m = re.match(r"^(`{3,}|~{3,})(.*)$", stripped)
        if m:
            marker = m.group(1)
            rest = m.group(2).strip()
            if not in_fence:
                in_fence = True
                fence_marker = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_marker and len(marker) >= fence_len and not rest:
                in_fence = False
                fence_marker = ""
                fence_len = 0
            out_lines.append("")
            continue
        if in_fence:
            out_lines.append("")
            continue
        cleaned = re.sub(r"`[^`\n]+`", "", unquoted)
        out_lines.append(cleaned)
    return "\n".join(out_lines)


def extract_code_fences(text: str) -> list[tuple[int, str, str]]:
    """Возвращает список (start_line, lang, body) для всех fenced code blocks."""
    blocks = []
    in_fence = False
    fence_marker = ""
    fence_len = 0
    lang = ""
    start_line = 0
    buf: list[str] = []
    for idx, line in enumerate(text.splitlines(), 1):
        unquoted = re.sub(r"^(?:\s*>\s*)+", "", line)
        stripped = unquoted.lstrip()
        m = re.match(r"^(`{3,}|~{3,})(.*)$", stripped)
        if m:
            marker = m.group(1)
            rest = m.group(2).strip()
            if not in_fence:
                in_fence = True
                fence_marker = marker[0]
                fence_len = len(marker)
                lang = rest.split()[0].lower() if rest else ""
                start_line = idx
                buf = []
                continue
            elif marker[0] == fence_marker and len(marker) >= fence_len and not rest:
                in_fence = False
                blocks.append((start_line, lang, "\n".join(buf)))
                continue
        if in_fence:
            buf.append(unquoted)
    return blocks


def check_file(path: str) -> tuple[list[str], list[str], int]:
    """Возвращает (errors, warnings, word_count)."""
    errors: list[str] = []
    warnings: list[str] = []

    with open(path, "r", encoding="utf-8") as f:
        raw = f.read()

    words = len(raw.split())
    basename = os.path.basename(path)
    is_index = bool(re.match(r"^0+\. ", basename))

    # 1. Запрет # H1 вне fenced blocks
    no_code = strip_fences_and_inline_code(raw)
    for idx, line in enumerate(no_code.splitlines(), 1):
        if re.match(r"^#\s+", line):
            errors.append(f"L{idx}: найден заголовок '# H1' (движок генерирует H1 из имени файла)")

    # 2. Первая непустая строка должна быть курсивным подзаголовком *...*
    non_empty = [ln.strip() for ln in raw.splitlines() if ln.strip()]
    if not non_empty:
        errors.append("пустой файл")
        return errors, warnings, 0
    first = non_empty[0]
    if not (first.startswith("*") and first.endswith("*") and len(first) > 4):
        errors.append("первая строка должна быть курсивным подзаголовком *...*")

    # 3. Запрет Mechanical Sympathy
    if MECH_SYMP_PATTERN.search(raw):
        errors.append("найден запрещённый штамп 'Mechanical Sympathy / механическое сочувствие'")

    # 4. Запрет ролеплея и 1-го лица
    for pat in ROLEPLAY_PATTERNS:
        if re.search(pat, no_code, re.I):
            errors.append(f"найден запрещённый ролеплей от 1-го лица: {pat}")

    # 5. Запрет AI-клише
    for pat in AI_CLICHES:
        if re.search(pat, no_code, re.I):
            errors.append(f"найдено AI-клише: {pat}")

    # 6. Запрет '!' в авторской прозе (0 восклицательных знаков в Томе 7)
    for idx, line in enumerate(no_code.splitlines(), 1):
        s = line.strip()
        s = re.sub(r"^(?:>\s*)?\[![A-Za-z0-9_-]+\]", "", s)
        s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
        s = re.sub(r"!\[\[[^\]]+\]\]", "", s)
        s = s.replace("!=", "")
        if "!" in s:
            errors.append(f"L{idx}: найден восклицательный знак '!' в прозе: {s[:80]}")

    # 7. Голые параметры $1, $2 в тексте (конфликт с KaTeX)
    no_latex = re.sub(r"\$\$[^$]+\$\$", "", no_code, flags=re.S)
    no_latex = re.sub(r"\$[^$\n]+\$", "", no_latex)
    for idx, line in enumerate(no_latex.splitlines(), 1):
        if BARE_PG_PARAM_RE.search(line):
            errors.append(f"L{idx}: обнаружен голый параметр $N вне бэктиков (сломает KaTeX)")

    bare_dollar_count = no_code.count("$$")
    if bare_dollar_count % 2 != 0:
        errors.append("нечётное число '$$' в тексте (сломает KaTeX)")

    # 8. Запрет игрушечных идентификаторов и архаичного io/ioutil в Go-коде
    for start_line, lang, body in extract_code_fences(raw):
        if lang == "go":
            m = FOO_BAR_RE.search(body)
            if m:
                errors.append(f"L{start_line}: игрушечный идентификатор '{m.group(1)}' в Go-коде")
            if LEGACY_API_RE.search(body):
                errors.append(f"L{start_line}: устаревший пакет 'io/ioutil' в Go-коде (используйте os/io)")

    # 9. Проверки для карточек (не 00. О разделе.md)
    if not is_index:
        head = "\n".join(raw.splitlines()[:12])
        if not GRADE_BADGE_RE.search(head):
            errors.append("отсутствует строка грейда '**Грейд:** `[...]`' в шапке карточки")

        sol_count = raw.count("> [!solution]")
        if sol_count < 1:
            errors.append("отсутствует спойлер '> [!solution]' с разбором контрольного вопроса/задачи")

        # Предупреждение если нет межтомной ссылки в профильных карточках (кроме Модуля 1)
        is_mod1 = "1. Стратегия и анатомия" in path
        if not is_mod1 and not CROSS_VOL_RE.search(raw):
            warnings.append("нет отсылки к каноническому тому серии ('Том 1'–'Том 6')")

        # Бюджет слов для Тома 7 (цель 500–1 100 слов; допускаем до ~1 550 для лайвкодинга с тестами)
        is_livecoding = "9. Практикум лайвкодинга" in path
        max_err = 1750 if is_livecoding else 1500
        max_warn = 1350 if is_livecoding else 1180
        if words < 420:
            errors.append(f"слишком короткая карточка: {words} слов (минимум 420, цель 500–1 100)")
        elif words < 500:
            warnings.append(f"коротковатая карточка: {words} слов (цель 500–1 100)")
        elif words > max_err:
            errors.append(f"слишком длинная карточка: {words} слов (максимум {max_err})")
        elif words > max_warn:
            warnings.append(f"длинноватая карточка: {words} слов (цель 500–1 100)")

    return errors, warnings, words


def main() -> int:
    targets = sys.argv[1:] or ["sources"]
    files: list[str] = []
    for t in targets:
        if os.path.isfile(t):
            files.append(t)
        elif os.path.isdir(t):
            for root, _, names in os.walk(t):
                for name in sorted(names):
                    if name.endswith(".md"):
                        files.append(os.path.join(root, name))
        else:
            print(f"ERROR: путь не найден: {t}", file=sys.stderr)
            return 2

    files.sort()
    total_err = 0
    total_warn = 0
    total_words = 0

    for fp in files:
        errs, warns, words = check_file(fp)
        total_words += words
        if errs:
            total_err += len(errs)
            print(f"FAIL {fp} ({words}w):")
            for e in errs:
                print(f"  [ERR]  {e}")
        if warns:
            total_warn += len(warns)
            if not errs:
                print(f"WARN {fp} ({words}w):")
            for w in warns:
                print(f"  [WARN] {w}")

    print(
        f"\nПроверено файлов: {len(files)}, всего слов: {total_words:,}, "
        f"ошибок: {total_err}, предупреждений: {total_warn}."
    )
    return 1 if total_err > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
