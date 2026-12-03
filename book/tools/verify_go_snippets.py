#!/usr/bin/env python3
"""
Верификатор Go 1.27 листингов и тестов для Тома 7 (`go-textbook-v2-vol7`).

Извлекает fenced `go` блоки из Markdown-файлов в `sources/`:
- блоки с `package ...` компилируются через `go build` / `go vet` в изоляции под `go 1.27`;
- блоки, содержащие `func Test...`, запускаются через `go test -race -count=1`;
- блоки с маркером `// broken` или `// compile error` в первых 5 строках пропускаются
  (а блоки с `// must-fail-compile` проверяются на ожидаемую ошибку компиляции).

Использование:
    python3 book/tools/verify_go_snippets.py sources
    python3 book/tools/verify_go_snippets.py "sources/9. Практикум лайвкодинга — типовые задачи на Go"
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile


def extract_go_blocks(path: str) -> list[tuple[int, str]]:
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    blocks: list[tuple[int, str]] = []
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
                if lang == "go":
                    blocks.append((start_line, "\n".join(buf)))
                continue
        if in_fence:
            buf.append(unquoted)

    return blocks


def find_md_files(targets: list[str]) -> list[str]:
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
            raise FileNotFoundError(t)
    files.sort()
    return files


def verify_block(tmp_root: str, idx: int, fp: str, line_no: int, body: str) -> tuple[bool, str, str]:
    """Возвращает (ok, kind, message)."""
    head_lines = "\n".join(body.splitlines()[:6]).lower()
    if "// skip-verify" in head_lines or "// broken" in head_lines:
        return True, "skip", ""

    must_fail = "// must-fail-compile" in head_lines

    pkg_match = re.search(r"^\s*package\s+([a-zA-Z_][a-zA-Z0-9_]*)", body, re.M)
    if not pkg_match:
        # Фрагменты без объявления package не компилируем отдельно (или оборачивать нельзя из-за контекста)
        return True, "fragment", ""

    pkg_name = pkg_match.group(1)
    has_test = bool(re.search(r"^\s*func\s+Test[A-Z0-9_]\w*\s*\(", body, re.M))
    has_bench = bool(re.search(r"^\s*func\s+Benchmark[A-Z0-9_]\w*\s*\(", body, re.M))

    # Пропускаем блоки с внешними зависимостями (например, pgx / kafka / testcontainers), если указан маркер
    if "// external-deps" in head_lines:
        return True, "skip-ext", ""

    case_dir = os.path.join(tmp_root, f"case_{idx:04d}")
    os.makedirs(case_dir, exist_ok=True)
    with open(os.path.join(case_dir, "go.mod"), "w", encoding="utf-8") as mf:
        mf.write("module snippetverify\n\ngo 1.27\n")

    filename = "main_test.go" if (has_test or has_bench) else ("main.go" if pkg_name == "main" else "lib.go")
    with open(os.path.join(case_dir, filename), "w", encoding="utf-8") as gf:
        gf.write(body + "\n")

    env = os.environ.copy()
    if "// jsonv2" in head_lines:
        env["GOEXPERIMENT"] = "jsonv2"
    if "// greenteagc" in head_lines:
        pass

    if must_fail:
        res = subprocess.run(["go", "build", "./..."], cwd=case_dir, env=env, capture_output=True, text=True)
        if res.returncode != 0:
            return True, "expected-fail", ""
        return False, "fail", f"{fp}:{line_no}: ожидалась ошибка компиляции (// must-fail-compile), но код скомпилировался"

    if has_test:
        res = subprocess.run(
            ["go", "test", "-race", "-count=1", "-timeout=20s", "./..."],
            cwd=case_dir,
            env=env,
            capture_output=True,
            text=True,
        )
        kind = "test-race"
    else:
        res = subprocess.run(
            ["go", "vet", "./..."],
            cwd=case_dir,
            env=env,
            capture_output=True,
            text=True,
        )
        if res.returncode == 0:
            res = subprocess.run(
                ["go", "build", "./..."],
                cwd=case_dir,
                env=env,
                capture_output=True,
                text=True,
            )
        kind = "build-vet"

    if res.returncode != 0:
        err_msg = (res.stderr or res.stdout).strip()
        return False, kind, f"{fp}:{line_no} [{kind}]:\n{err_msg}"

    return True, kind, ""


def main() -> int:
    targets = sys.argv[1:] or ["sources"]
    files = find_md_files(targets)
    tmp_root = tempfile.mkdtemp(prefix="vol7_go_verify_")

    stats = {"build-vet": 0, "test-race": 0, "expected-fail": 0, "fragment": 0, "skip": 0, "skip-ext": 0}
    failures: list[str] = []
    idx = 0

    try:
        for fp in files:
            for line_no, body in extract_go_blocks(fp):
                idx += 1
                ok, kind, msg = verify_block(tmp_root, idx, fp, line_no, body)
                stats[kind] = stats.get(kind, 0) + 1
                if not ok:
                    failures.append(msg)
    finally:
        shutil.rmtree(tmp_root, ignore_errors=True)

    print(
        f"Проверено Go-блоков: {idx} | "
        f"build+vet: {stats['build-vet']} | "
        f"go test -race: {stats['test-race']} | "
        f"expected-fail: {stats['expected-fail']} | "
        f"фрагментов без package: {stats['fragment']} | "
        f"пропущено: {stats['skip'] + stats['skip-ext']} | "
        f"ошибок: {len(failures)}"
    )
    for f in failures:
        print("FAIL:", f, file=sys.stderr)

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
