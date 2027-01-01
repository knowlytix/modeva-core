"""Build, check and run the notebooks that accompany the book.

    python -I .github/scripts/check_book.py build
    python -I .github/scripts/check_book.py check
    python -I .github/scripts/check_book.py run [--chapters 1-4] [--notebook PATH] [--jobs 2]

``build`` writes book/catalog.json from the notebook metadata, then writes every guide in book/ from that catalog.
``check`` reads the files without running them. ``run`` executes each notebook in a new kernel and an empty folder.
Only ``build`` works without nbformat. ``run`` also needs nbclient, ipykernel and the packages in PREINSTALLED.
"""

import argparse
import ast
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

# Parts, chapters and sections in the order of the book. Each lab has its number, file name and book section.
PARTS = [
    ("I", "Interpretable Predictive Models", [
        (1, "Interpretable Gradient Boosting Model", 1, [
            ("01", "credit-decision-and-data", "1.1"),
            ("02", "how-gradient-boosting-builds-a-score", "1.2"),
            ("03", "interactions-purification", "1.3"),
            ("04", "monotonicity-and-constraints", "1.4")]),
        (2, "Probability Calibration and Decision Rules", 1, [
            ("05", "population-calibration", "2.1"),
            ("06", "applicant-explanations-and-aarc", "2.2"),
            ("07", "mixture-of-experts", "2.3")])]),
    ("II", "Learning from Tables and Sequences", [
        (3, "Attention and In-Context Learning", 2, [
            ("01", "attention-as-kernel", "3.1"),
            ("02", "icl-and-residual-attention", "3.2"),
            ("03", "kumo-architecture-and-icl", "3.3")]),
        (4, "Context Selection and Model Adaptation", 2, [
            ("04", "context-selection", "4.1"),
            ("05", "deletion-and-gradient", "4.2"),
            ("06", "fanova-direct", "4.3"),
            ("07", "fanova-projection", "4.3"),
            ("08", "fine-tuning", "4.4")]),
        (5, "Time Series Forecasting and Conformal Prediction", 2, [
            ("09", "kumo-time-and-lags", "5.1"),
            ("10", "chronos3", "5.1"),
            ("11", "conditional-conformal", "5.2")]),
        (6, "Feature Learning from Event Histories", 3, [
            ("01", "histories-and-fixed-heads", "6.1"),
            ("02", "learned-temporal-heads", "6.2"),
            ("03", "pair-heads-and-interactions", "6.2"),
            ("04", "interpretation-and-model-handoff", "6.3"),
            ("05", "temporal-features-into-gbdt-core", "6.3"),
            ("06", "irregular-time-and-regression", "6.4")]),
        (7, "Generative Models for Event Sequences", 3, [
            ("07", "transactions-to-tokens", "7.1"),
            ("08", "causal-attention", "7.2"),
            ("09", "train-and-check-gpt", "7.3"),
            ("10", "generate-and-cache", "7.4"),
            ("11", "fraud-gpt-against-heads", "7.5")])]),
    ("III", "Model Validation and Monitoring", [
        (8, "Weakness Detection and Repair", 4, [
            ("01", "roles-and-baseline", "8.1"),
            ("02", "find-weak-regions", "8.2"),
            ("03", "test-repairs", "8.3")]),
        (9, "Distribution Shift and Model Monitoring", 4, [
            ("04", "measure-drift", "9.1"),
            ("05", "drift-damage", "9.2"),
            ("06", "monitor-and-respond", "9.3")]),
        (10, "Fairness Assessment and Policy Evaluation", 4, [
            ("07", "fairness-basics", "10.1"),
            ("08", "context-search", "10.2"),
            ("09", "confirm-under-drift", "10.3")])]),
    ("IV", "Language Model", [
        (11, "Classification by Prompting", 5, [
            ("01", "pretrained-slm", "11.1"),
            ("02", "complaint-data", "11.2"),
            ("03", "prompted-baseline", "11.3"),
            ("03B", "prompt-discovery", "11.4"),
            ("04", "calibrated-decisions", "11.5")]),
        (12, "Language Model Fine-Tuning and Evaluation", 5, [
            ("05", "sft-data", "12.1"),
            ("06", "lora-sft", "12.2"),
            ("07", "classifier-heads", "12.3"),
            ("08", "evaluate-routes", "12.4"),
            ("09", "preference-dpo", "12.5")]),
        (13, "Retrieval-Augmented Generation", 6, [
            ("01", "customer-questions", "13.1"),
            ("02", "dense-retrieval", "13.2")])]),
    ("V", "Knowledge Representation, Verification and Testing", [
        (14, "Ontologies and Structured Information Extraction", 6, [
            ("03", "extraction-schema", "14.1"),
            ("04", "prompt-discovery", "14.2"),
            ("05", "statement-review", "14.3")]),
        (15, "Knowledge Graph Construction and Retrieval", 6, [
            ("06", "building-the-graph", "15.1"),
            ("07", "retrieval-comparison", "15.2")]),
        (16, "Logical Verification of Claims", 6, [
            ("08", "answer-verification", "16.8–16.10")]),
        (17, "Geometric Memory and Calibration", 6, [
            ("09", "geometric-memory", "17.9–17.12")]),
        (18, "Experimental Design and Adversarial Testing", 7, [
            ("01", "test-scenarios", "18.1"),
            ("02", "experimental-design", "18.2"),
            ("03", "failure-analysis", "18.3"),
            ("04", "adversarial-testing", "18.4")])]),
    ("VI", "Governed Agents", [
        (19, "The Discovery Loop for Governed Agents", 7, [
            ("05", "champion-and-recipe", "19.1"),
            ("06", "policy-graph-and-rules", "19.2"),
            ("07", "one-round-of-the-loop", "19.3"),
            ("08", "qwen4-proposer", "19.4"),
            ("09", "bayesian-optimization", "19.5")]),
        (20, "Independent Evaluation and Authorization of Actions", 7, [
            ("10", "what-the-model-adds", "20.1"),
            ("11", "confirm-and-launch", "20.2")])]),
]
LABS, SECTIONS = [], {}
for _, _, _chapters in PARTS:
    for _chapter, _title, _day, _labs in _chapters:
        for _lab, _slug, _section in _labs:
            _path = f"book/ch{_chapter:02}/{_lab.lower()}-{_slug}.ipynb"
            LABS.append({"chapter": _chapter, "chapterTitle": _title, "day": _day, "lab": _lab, "path": _path})
            SECTIONS[_path] = _section
PATHS = [lab["path"] for lab in LABS]

BOOK = "Statistical Learning, Language Models, and Governed Agents: Methods and Applications in Banking"
BLOB = "https://github.com/knowlytix/modeva-core/blob/main/"
COLAB = "https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/"
SITE = "https://knowlytix.ai/books/notebooks/"
CORE = {"modeva-core": "0.1.0", "modeva-gbdt-core": "0.1.7", "modeva-tfm-core": "0.1.3", "modeva-gms-core": "0.1.5"}
PREINSTALLED = CORE | {"xgboost": "3.5.0", "z3-solver": "5.5.0.0"}

TEXT_KEYS = ("title", "summary", "scope")
CORE_SETUP = re.compile(r"%pip install -q modeva-core==0\.1\.0"
                        r"(?P<extra>(?: xgboost==3\.5\.0| z3-solver==5\.5\.0\.0){0,2})")
PLAIN_SETUP = re.compile(r"%pip install -q numpy pandas scikit-learn(?P<extra>(?: torch)?)")
# Modules that each setup line provides, directly or as a dependency.
PLAIN_MODULES = {"numpy", "pandas", "sklearn", "scipy", "joblib"}
CORE_MODULES = PLAIN_MODULES | {"modeva_gbdt", "modeva_tfm", "modeva_gms", "torch", "plotly", "statsmodels", "yaml",
                                "pydantic", "transformers", "jinja2"}
API = re.compile(r"modeva_(?:gbdt|tfm|gms)(?:\.[A-Za-z]\w*)+")
NETWORK = {"subprocess", "socket", "ftplib", "smtplib", "telnetlib", "http.client", "urllib.request", "webbrowser"}
URL = re.compile(r"https?://[^\s)\"'<>\]`\\]+")
MARKDOWN_LINK = re.compile(r"\]\(([^)\s]+)\)")
PRIVATE = {
    "a home directory": re.compile(r"(?:/home/|/Users/|/root/|[A-Za-z]:\\+Users\\)"),
    "an email address": re.compile(r"[\w.+-]+@[\w-]+\.[A-Za-z]{2,}"),
    "a credential": re.compile(r"gh[pousr]_\w{20,}|github_pat_\w{20,}|\bsk-[\w-]{20,}|\bhf_\w{20,}|AKIA[0-9A-Z]{16}|"
                               r"pypi-[\w-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY"),
}


# ---------------------------------------------------------------- notebooks

def read_notebook(root, path):
    """Return the parsed file, or raise ValueError with a short reason."""
    try:
        notebook = json.loads((root / path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ValueError("the file is missing") from None
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise ValueError(f"not a JSON file: {error}") from None
    if not isinstance(notebook, dict) or not isinstance(notebook.get("metadata"), dict) or not isinstance(
            notebook.get("cells"), list) or not all(isinstance(cell, dict) for cell in notebook["cells"]):
        raise ValueError("not a notebook")
    return notebook


def metadata_problems(info, lab):
    """Compare metadata.book with the contract and with the place of the notebook in the book."""
    keys = {"chapter", "day", "lab", "title", "summary", "scope", "apis"}
    if not isinstance(info, dict) or set(info) != keys:
        return [f"metadata.book must have exactly the keys {', '.join(sorted(keys))}"]
    problems = []
    for key in ("chapter", "day", "lab"):
        if type(info[key]) is not type(lab[key]) or info[key] != lab[key]:
            problems.append(f"metadata.book.{key} must be {lab[key]!r}")
    for key in TEXT_KEYS:
        value = info[key]
        if not isinstance(value, str) or not value or value != value.strip() or not value.isprintable():
            problems.append(f"metadata.book.{key} must be one line of text")
        elif key != "title" and value[-1] not in ".?!":
            problems.append(f"metadata.book.{key} must be a sentence with final punctuation")
        else:
            problems += [f"metadata.book.{key} contains {name}" for name, rule in PRIVATE.items() if rule.search(value)]
    apis = info["apis"]
    if not isinstance(apis, list) or not all(isinstance(a, str) and API.fullmatch(a) for a in apis) or len(
            set(apis)) != len(apis):
        problems.append("metadata.book.apis must list distinct public modeva_* import paths, or be empty")
    return problems


def link_problems(text, root):
    """Return the links that leave the published locations of this project."""
    problems = []
    for url in sorted({u.rstrip(".,;:") for u in URL.findall(text)}):
        target, _, anchor = url.partition("#")
        if url.startswith("http://"):
            problems.append(f"use https: {url}")
        elif "://colab.research.google.com/" in url and "/assets/" not in url:
            path = target.removeprefix(COLAB)
            if not target.startswith(COLAB) or not (path in PATHS or path.startswith("notebooks/")
                                                    and (root / path).is_file()):
                problems.append(f"unknown Colab link: {url}")
        elif re.match(r"https://github\.com/knowlytix/modeva-core/(?:blob|tree)/", url):
            path = target.removeprefix(BLOB)
            if not target.startswith(BLOB) or not (path in PATHS or (root / path).is_file()):
                problems.append(f"unknown repository link: {url}")
        elif re.match(r"https://github\.com/knowlytix/(?!modeva-core(?:\.git)?(?:[/?#]|$))", url):
            problems.append(f"link to another repository: {url}")
        elif target.startswith(SITE) and (target != SITE or anchor and not re.fullmatch(
                r"chapter-(?:[1-9]|1\d|20)", anchor)):
            problems.append(f"unknown companion link: {url}")
        elif re.match(r"https://(?:localhost|[\d.]+|[^/.]+)(?:[:/]|$)", url):
            problems.append(f"link to a private host: {url}")
    return problems


def text_of(cell):
    source = cell.get("source", "")
    return "".join(source) if isinstance(source, list) else source


def setup_of(source):
    """Return the modules that the setup line provides, or None for any other line."""
    source = source.strip()
    if match := CORE_SETUP.fullmatch(source):
        extra = match["extra"].split()
        if len(set(extra)) != len(extra):
            return None
        return CORE_MODULES | {{"xgboost": "xgboost", "z3-solver": "z3"}[e.split("==")[0]] for e in extra}
    if match := PLAIN_SETUP.fullmatch(source):
        return PLAIN_MODULES | set(match["extra"].split())
    return None


def dotted(node):
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    return ".".join([node.id, *reversed(parts)]) if isinstance(node, ast.Name) else None


def code_problems(tree, provided, apis):
    problems, modules, names = [], set(), {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                modules.add(alias.name)
                names[alias.asname or alias.name.split(".")[0]] = alias.name if alias.asname else alias.name.split(
                    ".")[0]
        elif isinstance(node, ast.ImportFrom):
            if node.level or any(alias.name == "*" for alias in node.names):
                problems.append("import named objects from installed packages")
                continue
            modules.add(node.module)
            for alias in node.names:
                modules.add(f"{node.module}.{alias.name}") if f"{node.module}.{alias.name}" in NETWORK else None
                names[alias.asname or alias.name] = f"{node.module}.{alias.name}"
        elif isinstance(node, (ast.Try, ast.TryStar)):
            # Such a handler would let the notebook finish without the package that it is about.
            caught = {dotted(n) for h in node.handlers for n in ast.walk(h.type or ast.Name("Exception"))}
            if caught & {"ImportError", "ModuleNotFoundError", "Exception", "BaseException"} and any(
                    isinstance(n, (ast.Import, ast.ImportFrom)) for part in node.body for n in ast.walk(part)):
                problems.append("do not catch a failed import")
    for module in sorted(modules):
        root = module.split(".")[0]
        if module in NETWORK:
            problems.append(f"do not use {module}")
        elif root not in provided and root not in sys.stdlib_module_names:
            problems.append(f"the setup cell does not install {root}")

    used = {node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute)}
    used |= {names.get(node.id, node.id).rsplit(".", 1)[-1] for node in ast.walk(tree) if isinstance(node, ast.Name)}
    problems += [f"{api} is listed but not used" for api in apis if api.rsplit(".", 1)[1] not in used]
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call) or not (name := dotted(node.func)):
            continue
        head, _, rest = name.partition(".")
        full = names.get(head, head) + (f".{rest}" if rest else "")
        if full in {"get_ipython", "exit", "quit", "sys.exit", "os._exit", "os.system", "os.popen"}:
            problems.append(f"do not call {full}")
        package = full.split(".")[0]
        # A package may offer one function at two import paths, so compare the package and the name.
        if package.startswith("modeva_") and not any(
                api.split(".")[0] == package and api.rsplit(".", 1)[1] in full.split(".")[1:] for api in apis):
            problems.append(f"add {full} to metadata.book.apis")
    # An assertion on a constant would always pass.
    if not any(isinstance(n, ast.Assert) and any(isinstance(part, ast.Name) for part in ast.walk(n.test))
               or isinstance(n, ast.Call) and (dotted(n.func) or "").rsplit(".", 1)[-1].startswith("assert_")
               for n in ast.walk(tree)):
        problems.append("add an assertion about a result")
    return sorted(set(problems))


def notebook_problems(root, lab):
    import nbformat

    try:
        notebook = read_notebook(root, lab["path"])
    except ValueError as error:
        return [str(error)]
    if (notebook.get("nbformat"), notebook.get("nbformat_minor")) != (4, 5):
        return ["use notebook format 4.5"]
    ids = [cell.get("id") for cell in notebook["cells"]]
    if None in ids or len(set(ids)) != len(ids):
        return ["give every cell its own id"]
    try:
        nbformat.validate(nbformat.from_dict(notebook))
    except Exception as error:
        return [f"invalid notebook: {str(error).splitlines()[0]}"]

    info = notebook["metadata"].get("book")
    problems = metadata_problems(info, lab)
    raw = (root / lab["path"]).read_text(encoding="utf-8")
    problems += [f"contains {name}" for name, pattern in PRIVATE.items() if pattern.search(raw)]
    if extra := set(notebook["metadata"]) - {"kernelspec", "language_info", "book"}:
        problems.append(f"remove the metadata {sorted(extra)}")
    if notebook["metadata"].get("kernelspec", {}).get("name") != "python3":
        problems.append("use the python3 kernel")
    for cell in notebook["cells"]:
        if re.search(r"@@[A-Za-z][A-Za-z0-9_-]*@@", text_of(cell)):
            problems.append(f"unresolved draft marker in cell {cell['id']}")
        # Tags such as raises-exception and skip-execution would hide a failure.
        if cell["metadata"]:
            problems.append(f"remove the metadata of cell {cell['id']}")
        if cell.get("attachments"):
            problems.append(f"remove the attachment of cell {cell['id']}")
        if cell.get("outputs") or cell.get("execution_count") is not None:
            problems.append(f"clear the outputs of cell {cell['id']}")

    markdown = "\n\n".join(text_of(cell) for cell in notebook["cells"] if cell["cell_type"] == "markdown")
    if not markdown.strip():
        problems.append("add explanatory text")
    problems += link_problems("\n\n".join(text_of(cell) for cell in notebook["cells"]), root)
    code = [cell for cell in notebook["cells"] if cell["cell_type"] == "code"]
    provided = setup_of(text_of(code[0])) if code else None
    if provided is None:
        return problems + ["the first code cell must be one of the accepted %pip lines"]
    if "modeva_tfm" in provided and not ("3.12" in markdown and "3.13" in markdown):
        problems.append("state that MoDeVa Core needs CPython 3.12 or 3.13")
    body = []
    for cell in code[1:]:
        # Shell commands and notebook magics are not valid Python, so this also rejects them.
        try:
            body += ast.parse(text_of(cell)).body
        except SyntaxError as error:
            return problems + [f"cell {cell['id']} is not plain Python: {error.msg}"]
    apis = info["apis"] if isinstance(info, dict) and isinstance(info.get("apis"), list) else []
    return problems + code_problems(ast.Module(body, []), provided, [a for a in apis if API.fullmatch(str(a))])


# ---------------------------------------------------------------- catalog and guides

def build_catalog(root):
    """Return the catalog in the order of the book, or stop with every metadata problem."""
    catalog, problems = [], []
    for lab in LABS:
        try:
            info = read_notebook(root, lab["path"])["metadata"].get("book")
            found = metadata_problems(info, lab)
        except ValueError as error:
            found = [str(error)]
        problems += [f"{lab['path']}: {problem}" for problem in found]
        if not found:
            catalog.append(lab | {key: info[key] for key in TEXT_KEYS} | {"apis": info["apis"]})
    if problems:
        raise SystemExit("\n".join(problems))
    return catalog


def escape(text):
    """Show metadata as plain text in Markdown."""
    return re.sub(r"([\\`*_\[\]|$~])", r"\\\1", text).replace("&", "&amp;").replace("<", "&lt;")


def section_label(path):
    section = SECTIONS[path]
    return f"Section{'s' if '–' in section else ''} {section}"


def book_page(catalog):
    lines = [
        "# Book companion", "",
        f"These {len(catalog)} notebooks accompany *{BOOK}* by Agus Sudjianto. They follow the parts, chapters and "
        f"sections of the book. The [companion page]({SITE}) lists the same notebooks with a search.", "",
        "**These are public adaptations.** Each notebook teaches the method of a section with new code and small "
        "synthetic data, so its numbers differ from the results printed in the book. Some labs replace a large "
        "pretrained model with a small one or with replies written for the example. Each chapter guide states what was "
        "simplified.", "",
        "The [package tutorials](../notebooks/README.md) are a separate collection. They introduce MoDeVa Core one "
        "method at a time and do not follow the book.", "",
        "## Running a notebook", "",
        "**In Colab**, choose *Open in Colab*, sign in with a Google account and select *Run all*. The first code cell "
        "installs the packages. If Colab asks for a restart after the installation, restart the session and run the "
        "remaining cells. No notebook needs a GPU, an API key or a model download.", "",
        "**On your own computer**, use CPython 3.12 or 3.13 on a [supported platform](../docs/installation.md). The "
        "following commands use a Linux shell.", "",
        "```bash", "git clone --depth 1 https://github.com/knowlytix/modeva-core.git", "cd modeva-core",
        "python3.12 -m venv .venv", "source .venv/bin/activate", "python -m pip install jupyterlab",
        "jupyter lab book", "```", "",
        "## Labs by chapter", "",
        "Lab numbers start again on each day of the course, as they do in the book. Two labs may share a section."]
    for number, part, chapters in PARTS:
        lines += ["", f"### Part {number}. {part}"]
        for chapter, title, day, _ in chapters:
            lines += ["", f"**[Chapter {chapter}. {title}](ch{chapter:02}/README.md)**", "",
                      "| Section | Lab | Notebook | Run |", "|---|---|---|---|"]
            lines += [f"| {SECTIONS[lab['path']]} | Day {day}, Lab {lab['lab']} | "
                      f"[{escape(lab['title'])}]({lab['path'].removeprefix('book/')}) | "
                      f"[Open in Colab]({COLAB}{lab['path']}) |" for lab in catalog if lab["chapter"] == chapter]
    lines += ["", "## Checks and corrections", "",
              "The [book workflow](../.github/workflows/book.yml) runs every notebook from the first cell to the last on "
              "Linux x86-64 with Python 3.13. The [catalog](catalog.json) holds the title, summary, scope and MoDeVa "
              "functions of each lab. Please report a problem through "
              "[GitHub Issues](https://github.com/knowlytix/modeva-core/issues)."]
    return "\n".join(lines) + "\n"


def chapter_page(catalog, part, chapter, title, day):
    labs = [lab for lab in catalog if lab["chapter"] == chapter]
    intro = ("One notebook accompanies this chapter. It is a public adaptation on synthetic data and does not reproduce "
             "the results in the book." if len(labs) == 1 else
             f"{len(labs)} notebooks accompany this chapter. They are public adaptations on synthetic data and do not "
             "reproduce the results in the book.")
    lines = [f"# Chapter {chapter}. {title}", "",
             f"Part {part[0]}. {part[1]} · [All chapters](../README.md) · [Companion page]({SITE}#chapter-{chapter})", "",
             f"{intro} *Scope* states how each lab differs from the full study."]
    for lab in labs:
        name = lab["path"].rsplit("/", 1)[1]
        lines += ["", f"## Lab {lab['lab']}. {escape(lab['title'])}", "",
                  f"{section_label(lab['path'])} · Day {day} · [Notebook]({name}) · "
                  f"[Open in Colab]({COLAB}{lab['path']})", "",
                  escape(lab["summary"]), "", f"**Scope.** {escape(lab['scope'])}"]
        if lab["apis"]:
            lines += ["", "**MoDeVa Core.** " + ", ".join(f"`{api}`" for api in lab["apis"])]
    links = [f"[{label} Chapter {n}](../ch{n:02}/README.md)"
             for label, n in (("Previous:", chapter - 1), ("Next:", chapter + 1)) if 1 <= n <= LABS[-1]["chapter"]]
    return "\n".join([*lines, "", "---", "", " · ".join(links)]) + "\n"


def build_files(root):
    """Return every generated file. The guides read the catalog in the form in which it is published."""
    text = json.dumps(build_catalog(root), indent=2, ensure_ascii=False) + "\n"
    catalog = json.loads(text)
    files = {"book/catalog.json": text, "book/README.md": book_page(catalog)}
    for number, name, chapters in PARTS:
        for chapter, title, day, _ in chapters:
            files[f"book/ch{chapter:02}/README.md"] = chapter_page(catalog, (number, name), chapter, title, day)
    return files


def build(root):
    files = build_files(root)
    for name, text in files.items():
        (root / name).write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote the catalog and {len(files) - 1} guides for {len(LABS)} notebooks.")


def check(root):
    try:
        import nbformat  # noqa: F401
    except ImportError:
        raise SystemExit("Install nbformat to check the notebooks.")
    problems = [f"{lab['path']}: {problem}" for lab in LABS for problem in notebook_problems(root, lab)]
    guides = ["book/README.md", *(f"book/ch{n:02}/README.md" for n in range(1, LABS[-1]["chapter"] + 1))]
    expected = {*PATHS, *guides, "book/catalog.json"}
    found = {p.relative_to(root).as_posix() for p in (root / "book").rglob("*") if p.is_file() or p.is_symlink()}
    problems += [f"{name}: not part of the book companion" for name in sorted(found - expected)]
    for name in ["README.md", *guides]:
        if not (root / name).is_file():
            problems.append(f"{name}: the file is missing")
            continue
        text = (root / name).read_text(encoding="utf-8")
        problems += [f"{name}: {problem}" for problem in link_problems(text, root)]
        problems += [f"{name}: contains {label}" for label, pattern in PRIVATE.items() if pattern.search(text)]
        problems += [f"{name}: broken link {target}" for target in MARKDOWN_LINK.findall(text)
                     if not re.match(r"https?://|#", target)
                     and not (root / name).parent.joinpath(target.split("#")[0]).exists()]
        if name == "README.md" and "](book/README.md)" not in text:
            problems.append("README.md: link to book/README.md")
    if not problems:
        problems = [f"{name}: run the build command to update this file" for name, text in build_files(root).items()
                    if not (root / name).is_file() or (root / name).read_bytes() != text.encode("utf-8")]
    if problems:
        raise SystemExit("\n".join(problems))
    print(f"{len(LABS)} notebooks, the catalog and the guides are consistent.")


# ---------------------------------------------------------------- execution

def execute(root, path):
    """Run one notebook with this interpreter as its kernel, then check what it used."""
    import nbformat
    from importlib import import_module
    from importlib.metadata import version
    from pkgutil import resolve_name
    from nbclient import NotebookClient
    from nbclient.exceptions import CellExecutionError, CellTimeoutError, DeadKernelError

    notebook = nbformat.read(root / path, as_version=4)
    first = next(i for i, cell in enumerate(notebook.cells) if cell.cell_type == "code")
    # IPython reports a failed %pip command only in this variable, and the notebook would continue.
    notebook.cells.insert(first + 1, nbformat.v4.new_code_cell(
        "if _exit_code != 0:\n    raise RuntimeError(f'the setup cell failed with exit code {_exit_code}')"))
    with tempfile.TemporaryDirectory() as folder:
        client = NotebookClient(notebook, timeout=600, kernel_name="python3", allow_errors=False,
                                force_raise_errors=True, resources={"metadata": {"path": folder}})
        try:
            client.execute()
        except (CellExecutionError, CellTimeoutError, DeadKernelError) as error:
            raise SystemExit(f"{path}: {error}")
    if missed := [cell.id for cell in notebook.cells
                  if cell.cell_type == "code" and cell.source.strip() and cell.execution_count is None]:
        raise SystemExit(f"{path}: these cells did not run: {missed}")
    if "modeva-core" in notebook.cells[first].source:
        for name, expected in CORE.items():
            if version(name) != expected:
                raise SystemExit(f"{path}: expected {name} {expected}, found {version(name)}")
        for package in ("modeva_gbdt", "modeva_tfm", "modeva_gms"):
            if not hasattr(import_module(package), "__compiled__"):
                raise SystemExit(f"{path}: {package} is not a compiled release")
    for api in notebook.metadata["book"]["apis"]:
        try:
            resolve_name(api)
        except (ImportError, AttributeError) as error:
            raise SystemExit(f"{path}: {api} is not available ({error})")


def run_one(root, path):
    """Start a separate process with its own home folder, so that notebooks share only the installed packages."""
    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="book-") as home:
        # Pass on only what the kernel needs, so that no token or personal setting reaches a notebook.
        env = {name: os.environ[name] for name in ("SYSTEMROOT", "LANG", "OMP_NUM_THREADS") if name in os.environ}
        # Everything is installed already. PIP_NO_INDEX makes a setup line fail if that is not true.
        env |= {"PATH": os.pathsep.join([str(Path(sys.executable).parent), os.defpath]), "HOME": home,
                "USERPROFILE": home, "PIP_NO_INDEX": "1", "PIP_DISABLE_PIP_VERSION_CHECK": "1",
                "CUDA_VISIBLE_DEVICES": "", "HF_HUB_OFFLINE": "1", "MPLBACKEND": "agg"}
        done = subprocess.run([sys.executable, "-I", __file__, "--root", str(root), "execute", path], env=env, cwd=home,
                              text=True, encoding="utf-8", errors="replace", stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT)
    if done.returncode:
        print(done.stdout, flush=True)
    print(f"{'FAIL' if done.returncode else 'ok'}  {path}  {time.monotonic() - started:.0f} s", flush=True)
    return done.returncode == 0


def run(root, paths, jobs):
    from importlib.metadata import PackageNotFoundError, version

    for name, expected in PREINSTALLED.items():
        try:
            installed = version(name)
        except PackageNotFoundError:
            installed = "no release"
        if installed != expected:
            raise SystemExit(f"Install {name}=={expected} before the run. This environment has {installed}.")
    with ThreadPoolExecutor(jobs) as pool:
        passed = list(pool.map(lambda path: run_one(root, path), paths))
    if not all(passed):
        raise SystemExit(f"{passed.count(False)} of {len(paths)} notebooks failed.")
    print(f"{len(paths)} notebooks ran without an error.")


def chapter_range(text):
    match = re.fullmatch(r"(\d+)(?:-(\d+))?", text)
    first, last = (int(match[1]), int(match[2] or match[1])) if match else (0, 0)
    if not 1 <= first <= last <= LABS[-1]["chapter"]:
        raise argparse.ArgumentTypeError("use one chapter or a range such as 1-4")
    return range(first, last + 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2], help="repository to read")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("build")
    commands.add_parser("check")
    runner = commands.add_parser("run")
    runner.add_argument("--chapters", type=chapter_range, default=chapter_range("1-20"))
    runner.add_argument("--notebook", action="append", choices=PATHS, metavar="PATH")
    runner.add_argument("--jobs", type=int, default=1, help="notebooks to run at the same time")
    commands.add_parser("execute").add_argument("path", choices=PATHS)
    args = parser.parse_args()
    root = args.root.resolve()
    if args.command == "build":
        build(root)
    elif args.command == "check":
        check(root)
    elif args.command == "run":
        run(root, args.notebook or [lab["path"] for lab in LABS if lab["chapter"] in args.chapters], args.jobs)
    else:
        execute(root, args.path)


if __name__ == "__main__":
    main()
