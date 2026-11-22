# Том 7. Атлас технических собеседований по Go и Backend

> Структурированный справочник к техническим интервью по Go, базам данных, сетям, System Design, рантайму и эволюции Go 1.25–1.27 с разбивкой по грейдам.

* **Серия:** `go-textbook-v2` (Том 7 из 7)
* **Входные требования:** Рекомендуется после прохождения Томов 1–6 как инструмент систематизации и повторения перед интервью.
* **Целевая версия Go:** `Go 1.25–1.27`
* **Движок:** `html-textbook-engine` (100% Offline-First, сборка в `dist/` для `file:///` и GitHub Pages)

## Сборка и проверка локально

```bash
python3 -m pip install -r requirements.txt
python3 -m engine.build --all --strict
python3 -m engine.audit --strict --no-mermaid-runtime
```

Открыть локально: `xdg-open dist/index.html`.
