# Том 7. Атлас технических собеседований по Go и Backend

> Структурированный справочник к техническим интервью по Go, базам данных, сетям, System Design, рантайму и эволюции Go 1.25–1.27 с разбивкой по грейдам `Junior → Middle → Senior → Staff`.

* **Серия:** `go-textbook-v2` (Том 7 из 7)
* **Версия:** `0.9.0` (контент, блок Go 1.24–1.27, практикум лайвкодинга и иллюстрации завершены; впереди Фактчек v5 → `1.0.0`)
* **Входные требования:** Рекомендуется после прохождения Томов 1–6 как инструмент систематизации и повторения перед интервью.
* **Целевая версия Go:** `Go 1.25–1.27` (проверено на `go1.27.1`)
* **Состав:** 10 модулей, **109 тематических карточек** (+ 10 вводных страниц `00. О разделе.md` = 119 страниц), **36 SVG-иллюстраций** (10 инженерных обложек и 26 технических схем), **68 диаграмм Mermaid**.
* **Движок:** `html-textbook-engine` v1.19.0 (100% Offline-First, сборка в `dist/` для `file:///` и GitHub Pages)

## Сборка и проверка локально

```bash
python3 -m pip install -r requirements.txt
python3 book/tools/check_style_vol7.py sources
python3 book/tools/verify_go_snippets.py sources
python3 -m engine.build --all --strict
python3 -m engine.audit --strict --katex-runtime       # локально (нужен Firefox)
python3 -m engine.audit --strict --no-mermaid-runtime  # базовый аудит (как в CI)
```

Открыть локально: `xdg-open dist/index.html`.
