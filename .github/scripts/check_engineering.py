"""Build, check and run the notebooks that accompany the engineering book.

    python -I .github/scripts/check_engineering.py build
    python -I .github/scripts/check_engineering.py check
    python -I .github/scripts/check_engineering.py run [--chapters 1-4] [--notebook PATH] [--jobs 2]

``build`` writes engineering/README.md from the list below and engineering/catalog.json from the notebook metadata.
``check`` reads the files without running them and needs nbformat.
``run`` executes each notebook in a new kernel and an empty folder. It also needs nbclient and ipykernel.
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

# Chapters in the order of the book. Each has a title, a description for the README and its notebooks.
# Each notebook has a lab number, a book section, a file name and a title. True marks a supplement to a lab.
CHAPTERS = [
    ("From Notebook to Enterprise AI Service",
     "A credit score computed in a notebook must become a service that other programs can call. These labs cover the "
     "files that travel with a model, the interface that receives a request and the container that holds the program "
     "with the software it needs.", [
         ("E01", "1.1", "e01-package-credit-score", "Model Package"),
         ("E02", "1.3", "e02-inference-api", "Inference API"),
         ("E03", "1.4", "e03-container", "Container")]),
    ("Language Model Serving and Inference Optimization",
     "A language model writes its answer one token at a time. A token is a word or a piece of a word. These labs study "
     "the memory and time that this takes, the effect of storing numbers with fewer bits, and adapters, which are small "
     "sets of weights added to a shared model.", [
         ("E04", "2.4", "e04-memory", "Memory"),
         ("E05", "2.6", "e05-private-serving", "Private Serving"),
         ("E06", "2.6", "e06-precision", "Precision"),
         ("E07", "2.8", "e07-batching", "Batching"),
         ("E08", "2.7", "e08-adapters", "Adapters")]),
    ("Inference Gateway and API Management",
     "A gateway is a program that receives every request before a model does. These labs examine how it selects a model, "
     "checks the caller, limits spending and responds when a model fails.", [
         ("E09", "3.4", "e09-gateway", "Gateway"),
         ("E09", "3.4", "e09-live-gateway", "Gateway Decisions with Two Models", True),
         ("E10", "3.5", "e10-access-budgets", "Access and Budgets"),
         ("E11", "3.6", "e11-fallback", "Fallback")]),
    ("Security, Guardrails and Trust Boundaries",
     "A trust boundary is a point where data passes from a source we do not control into a system we do. These labs list "
     "the threats at such points and test defensive rules on fictitious records.", [
         ("E12", "4.1", "e12-threat-model", "Threat Model"),
         ("E13", "4.4", "e13-untrusted-text", "Defensive Regression"),
         ("E14", "4.5", "e14-tool-isolation", "Tool Isolation")]),
    ("Enterprise Retrieval and Knowledge Services",
     "A retrieval service finds the documents that support an answer. These labs store documents, select the version in "
     "force on a given date and apply entitlements, which state who may read each document.", [
         ("E15", "5.2", "e15-persistent-knowledge", "Persistent Knowledge"),
         ("E16", "5.3", "e16-effective-dates", "Effective Dates"),
         ("E17", "5.5", "e17-entitlements", "Entitlements")]),
    ("LLM Harness and Runtime Assurance",
     "LLM stands for large language model. A harness is the program around the model that checks each answer before it "
     "is used. These labs check the form of an answer, compare its claims with evidence and decide whether an action "
     "may proceed.", [
         ("E18", "6.2", "e18-typed-harness", "Typed Harness"),
         ("E19", "6.5", "e19-verification-services", "Verification Services"),
         ("E20", "6.6", "e20-residual-semantics", "Residual Semantics"),
         ("E21", "6.8", "e21-assurance-gate", "Assurance Gate")]),
    ("Agent Orchestration and Governed Execution",
     "An agent is a program that chooses its next step from earlier results. These labs record a search, compare "
     "methods that propose candidates, resume interrupted work and confirm a result on data that the search did not "
     "use.", [
         ("E22", "7.2", "e22-persistent-search", "Persistent Search"),
         ("E23", "7.4", "e23-proposer-comparison", "Proposer Comparison"),
         ("E24", "7.7", "e24-recovery", "Interrupted Work"),
         ("E25", "7.10", "e25-confirmation", "Independent Confirmation")]),
    ("System Evaluation and Observability",
     "An evaluation of a system covers every step from the request to the final action. These labs measure complete "
     "systems, follow one request through its steps with a trace and search for the conditions under which a system "
     "fails.", [
         ("E26", "8.1", "e26-system-evaluation", "System Evaluation"),
         ("E26", "8.1", "e26-paired-qa", "Paired Evaluation of Three Answering Methods", True),
         ("E27", "8.5", "e27-tracing", "Tracing"),
         ("E28", "8.4", "e28-failure-discovery", "Failure Discovery"),
         ("E29", "8.9", "e29-dashboard", "Dashboard")]),
    ("MLOps, LLMOps and Release Governance",
     "MLOps and LLMOps are the practices for releasing and maintaining machine learning models and language models. "
     "These labs list the exact parts of a release, test it against stated limits and send it a small share of requests "
     "before full use. This last step is called a canary release.", [
         ("E30", "9.2", "e30-release-manifest", "Release Manifest"),
         ("E31", "9.6", "e31-release-gates", "Release Gates"),
         ("E32", "9.7", "e32-canary-and-rollback", "Canary and Rollback")]),
    ("Enterprise Integration and Capstone Implementation",
     "The last chapter connects the earlier parts to the other systems of a bank. These labs exchange records between "
     "systems, keep a registry of the AI systems in use, plan a model validation and decide whether the evidence is "
     "sufficient for acceptance.", [
         ("E33", "10.2", "e33-enterprise-integration", "Enterprise Integration"),
         ("E34", "10.4", "e34-active-registry", "Active Registry"),
         ("E35", "10.7", "e35-validation-assistant", "Validation Assistant"),
         ("E35", "10.7", "e35-model-planner", "Testing a Model’s Proposed Plan", True),
         ("E36", "10.8", "e36-enterprise-acceptance", "Enterprise Acceptance")]),
]
LABS = [{"chapter": number, "chapterTitle": chapter, "lab": lab, "section": section, "supplement": bool(supplement),
         "path": f"engineering/ch{number:02}/{name}.ipynb", "title": title}
        for number, (chapter, _, labs) in enumerate(CHAPTERS, 1)
        for lab, section, name, title, *supplement in labs]
PATHS = [lab["path"] for lab in LABS]

BOOK = "Enterprise AI Engineering and Governed Deployment"
README, CATALOG = "engineering/README.md", "engineering/catalog.json"
BLOB = "https://github.com/knowlytix/modeva-core/blob/main/"
COLAB = "https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/"
SITE = "https://knowlytix.ai/books/engineering/notebooks/"
PYTHONS = {(3, 12), (3, 13)}

# Python 3.13 no longer has these modules, although Python 3.12 still lists them.
REMOVED = set("aifc audioop cgi cgitb chunk crypt imghdr mailcap msilib nis nntplib ossaudiodev pipes sndhdr spwd sunau "
              "telnetlib uu xdrlib lib2to3".split())
# The notebooks use no network, other processes, environment variables or imports that this script cannot see.
FORBIDDEN_MODULES = set("socket socketserver ssl http.client http.server urllib.request ftplib smtplib imaplib poplib "
                        "xmlrpc webbrowser subprocess multiprocessing pty ctypes importlib runpy pip ensurepip".split())
FORBIDDEN_NAMES = re.compile(
    r"os\.(?:environb?|getenvb?|putenv|unsetenv|system|popen|fork\w*|exec\w+|spawn\w+|posix_spawnp?|_exit)|sys\.exit|"
    r"concurrent\.futures\.(?:process\.)?ProcessPoolExecutor|"
    r"asyncio\.(?:open_(?:unix_)?connection|start_(?:unix_)?server|create_subprocess_\w+)")
FORBIDDEN_CALLS = {"exec", "eval", "__import__", "get_ipython", "input", "exit", "quit"}
MARKERS = re.compile(r"@@[A-Za-z][\w-]*@@|\{\{\s*[A-Z][A-Z0-9_ ]*\}\}|\b(?:TODO|FIXME|TBD|XXX)\b|"
                     r"^(?:<{7}|>{7}) ", re.MULTILINE)
RESERVED_HOST = r"(?:[\w-]+\.)*(?:example(?:\.(?:com|org|net))?|test|invalid)"
PRIVATE = {
    "a home directory": re.compile(r"/home/|/Users/|/root/|[A-Za-z]:\\+Users\\"),
    "an email address": re.compile(rf"[\w.+-]+@(?!{RESERVED_HOST}\b(?!\.\w))[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{{2,}}\b"),
    "a private network address": re.compile(r"\blocalhost\b|(?<![\d.])(?:(?:127|10)\.\d{1,3}|192\.168|"
                                            r"172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}(?!\.?\d)"),
    "a credential": re.compile(r"gh[pousr]_\w{20,}|github_pat_\w{20,}|\bsk-[\w-]{20,}|\bhf_\w{20,}|AKIA[0-9A-Z]{16}|"
                               r"pypi-[\w-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY"),
}
URL = re.compile(r"https?://[^\s)\"'<>\]`\\]+")
MARKDOWN_LINK = re.compile(r"\]\(([^)\s]+)\)")

# Inserted before the first cell of a run. It stops network use and new processes that the static check missed.
GUARD = '''import sys
def _guard(event, args):
    if event in {"socket.connect", "socket.getaddrinfo", "socket.sendto", "subprocess.Popen", "os.system", "os.exec",
                 "os.fork", "os.forkpty", "os.posix_spawn"}:
        raise RuntimeError(f"a notebook must not use {event}")
sys.addaudithook(_guard)'''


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


def text_of(cell):
    source = cell.get("source", "")
    return "".join(source) if isinstance(source, list) else source


def metadata_problems(info, lab):
    """Compare metadata.engineering with the list in this script."""
    keys = {*lab, "summary", "scope"}
    if not isinstance(info, dict) or set(info) != keys:
        return [f"metadata.engineering must have exactly the keys {', '.join(sorted(keys))}"]
    # The type matters because Python treats True and 1 as equal.
    problems = [f"metadata.engineering.{key} must be {value!r}" for key, value in lab.items()
                if type(info[key]) is not type(value) or info[key] != value]
    for key in ("summary", "scope"):
        value = info[key]
        if not isinstance(value, str) or not value or value != value.strip() or not value.isprintable():
            problems.append(f"metadata.engineering.{key} must be one line of text")
        elif value[-1] not in ".?!":
            problems.append(f"metadata.engineering.{key} must end with a full stop")
    return problems


def text_problems(text):
    problems = [f"contains {name}: {match[0]}" for name, rule in PRIVATE.items() if (match := rule.search(text))]
    return problems + [f"unresolved draft marker {marker}" for marker in sorted(set(MARKERS.findall(text)))]


def link_problems(text):
    """Return web links that are not secure, not public or not part of this project."""
    problems = []
    for url in sorted({u.rstrip(".,;:*") for u in URL.findall(text)}):
        target, _, anchor = url.partition("#")
        host = re.sub(r"^https?://|[/:?].*", "", target)
        if re.fullmatch(RESERVED_HOST, host):
            continue  # These names are reserved for examples and lead nowhere.
        if url.startswith("http://"):
            problems.append(f"use https: {url}")
        elif not re.fullmatch(r"(?:[\w-]+\.)+[A-Za-z]{2,}", host) or re.search(r"\.(?:local|internal|corp|lan)$", host):
            problems.append(f"link to a private host: {url}")
        elif host == "colab.research.google.com" and target.removeprefix(COLAB) not in PATHS:
            problems.append(f"unknown Colab link: {url}")
        elif re.match(r"https://github\.com/knowlytix(?:/|$)", url) and not (
                url in {"https://github.com/knowlytix/modeva-core", "https://github.com/knowlytix/modeva-core.git",
                        "https://github.com/knowlytix/modeva-core/issues"}
                or target.removeprefix(BLOB) in {*PATHS, README, CATALOG}):
            problems.append(f"unknown repository link: {url}")
        elif target.startswith("https://knowlytix.ai/books/engineering/") and (target != SITE or anchor and anchor not in {
                f"chapter-{number}" for number in range(1, len(CHAPTERS) + 1)}):
            problems.append(f"unknown companion link: {url}")
    return problems


def dotted(node):
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    return ".".join([node.id, *reversed(parts)]) if isinstance(node, ast.Name) else None


def code_problems(tree):
    """Check imports, forbidden names and the presence of an assertion."""
    problems, modules, names = set(), set(), {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                modules.add(alias.name)
                top = alias.name.split(".")[0]
                names[alias.asname or top] = alias.name if alias.asname else top
        elif isinstance(node, ast.ImportFrom):
            if node.level or any(alias.name == "*" for alias in node.names):
                problems.add("import named objects from the standard library")
                continue
            for alias in node.names:
                # The imported object may itself be a module, as in "from urllib import request".
                modules.add(f"{node.module}.{alias.name}")
                names[alias.asname or alias.name] = f"{node.module}.{alias.name}"
    for module in modules:
        parts = module.split(".")
        if parts[0] not in sys.stdlib_module_names or parts[0] in REMOVED:
            problems.add(f"{parts[0]} is not in the standard library of Python 3.12 and 3.13")
        if found := FORBIDDEN_MODULES & {".".join(parts[:n]) for n in range(1, len(parts) + 1)}:
            problems.add(f"do not use {min(found)}")
    for node in ast.walk(tree):
        if isinstance(node, (ast.Name, ast.Attribute)) and (name := dotted(node)):
            head, _, rest = name.partition(".")
            full = names.get(head, "") + (f".{rest}" if rest else "")
            if FORBIDDEN_NAMES.fullmatch(full):
                problems.add(f"do not use {full}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALLS:
            problems.add(f"do not call {node.func.id}")
    # An assertion on a constant would always pass.
    if not any(isinstance(node, ast.Assert) and any(isinstance(part, ast.Name) for part in ast.walk(node.test))
               for node in ast.walk(tree)):
        problems.add("add an assertion about a result")
    return sorted(problems)


def notebook_problems(root, lab):
    import nbformat

    try:
        notebook = read_notebook(root, lab["path"])
    except ValueError as error:
        return [str(error)]
    if (notebook.get("nbformat"), notebook.get("nbformat_minor")) != (4, 5):
        return ["use notebook format 4.5"]
    cells = notebook["cells"]
    ids = [cell.get("id") for cell in cells]
    if None in ids or len(set(map(str, ids))) != len(ids):
        return ["give every cell its own id"]
    try:
        nbformat.validate(nbformat.from_dict(notebook))
    except Exception as error:
        return [f"invalid notebook: {str(error).splitlines()[0]}"]

    metadata = notebook["metadata"]
    problems = metadata_problems(metadata.get("engineering"), lab)
    if extra := set(metadata) - {"kernelspec", "language_info", "engineering"}:
        problems.append(f"remove the metadata {sorted(extra)}")
    if metadata.get("kernelspec", {}).get("name") != "python3":
        problems.append("use the python3 kernel")
    if metadata.get("language_info", {}).get("name") != "python":
        problems.append("set the language to python")
    for cell in cells:
        # Tags such as raises-exception and skip-execution would hide a failure.
        if cell["metadata"]:
            problems.append(f"remove the metadata of cell {cell['id']}")
        if cell.get("attachments"):
            problems.append(f"remove the attachment of cell {cell['id']}")
        if cell.get("outputs") or cell.get("execution_count") is not None:
            problems.append(f"clear the outputs of cell {cell['id']}")

    # Parsed strings are easier to match than the escaped text of the file.
    text = "\n\n".join([json.dumps(metadata, ensure_ascii=False), *map(text_of, cells)])
    problems += text_problems(text) + link_problems(text)
    markdown = "\n\n".join(text_of(cell) for cell in cells if cell["cell_type"] == "markdown")
    first = text_of(cells[0]) if cells and cells[0]["cell_type"] == "markdown" else ""
    if first.split("\n")[0].strip() != f"# {lab['title']}":
        problems.append(f"begin with the heading # {lab['title']}")
    targets = MARKDOWN_LINK.findall(re.sub(r"```.*?```|`[^`\n]*`|\$[^$]*\$", "", markdown, flags=re.DOTALL))
    for name, link in (("Colab", COLAB + lab["path"]), ("companion", f"{SITE}#chapter-{lab['chapter']}")):
        if link not in targets:
            problems.append(f"add the {name} link {link}")
    problems += [f"Colab cannot open the relative link {target}" for target in targets
                 if not re.match(r"https?://|#", target)]

    body = []
    for cell in cells:
        if cell["cell_type"] == "code":
            # Shell commands and notebook magics are not valid Python, so this also rejects them.
            try:
                body += ast.parse(text_of(cell)).body
            except SyntaxError as error:
                problems.append(f"cell {cell['id']} is not plain Python: {error.msg}")
    return problems + code_problems(ast.Module(body, []))


# ---------------------------------------------------------------- catalog and README

def catalog_text(root):
    """Return the catalog in the order of the book, or stop with every metadata problem."""
    catalog, problems = [], []
    for lab in LABS:
        try:
            info = read_notebook(root, lab["path"])["metadata"].get("engineering")
            found = metadata_problems(info, lab)
        except ValueError as error:
            found = [str(error)]
        problems += [f"{lab['path']}: {problem}" for problem in found]
        if not found:
            catalog.append(lab | {"summary": info["summary"], "scope": info["scope"]})
    if problems:
        raise SystemExit("\n".join(problems))
    return json.dumps(catalog, indent=2, ensure_ascii=False) + "\n"


def readme_text():
    extra = sum(lab["supplement"] for lab in LABS)
    lines = [
        "# Engineering book companion", "",
        f"These {len(LABS)} notebooks accompany *{BOOK}* by Agus Sudjianto. They contain {len(LABS) - extra} numbered "
        f"labs and {extra} supplements. A supplement is a second notebook for the same lab. The [companion page]({SITE}) "
        "lists the same notebooks.", "",
        "**These are public adaptations.** Each notebook explains one method from the book with new code and small "
        "synthetic examples. Its results differ from those printed in the book. Servers, language models and bank "
        "systems are represented by short Python programs. Each entry in the [catalog](catalog.json) has a summary of "
        "the notebook and a *scope* that states what was simplified.", "",
        "The notebooks for the first book are in a [separate folder](../book/README.md).", "",
        "## Running a notebook", "",
        "**In Colab**, choose *Open in Colab*, sign in with a Google account and select *Run all*. Colab is a Google "
        "service that runs notebooks in a web browser.", "",
        "**On your own computer**, use Python 3.12 or 3.13. The following commands use a Linux or macOS shell. They "
        "install JupyterLab, the program that opens the notebooks.", "",
        "```bash", "git clone --depth 1 https://github.com/knowlytix/modeva-core.git", "cd modeva-core",
        "python3 -m venv .venv", "source .venv/bin/activate", "python -m pip install jupyterlab",
        "jupyter lab engineering", "```", "",
        "The notebooks import only the standard library, which is the set of modules included with Python. Their code "
        "needs no GPU, API key, model download or network access.", "",
        "## Labs by chapter", "",
        "The notebooks appear in the order of the book. The section column gives the section that explains the method."]
    for number, (title, description, _) in enumerate(CHAPTERS, 1):
        lines += ["", f"### Chapter {number}. {title}", "", description, "",
                  "| Section | Lab | Notebook | Run |", "|---|---|---|---|"]
        lines += [f"| {lab['section']} | {lab['lab']}{' supplement' if lab['supplement'] else ''} | "
                  f"[{lab['title']}]({lab['path'].removeprefix('engineering/')}) | "
                  f"[Open in Colab]({COLAB}{lab['path']}) |" for lab in LABS if lab["chapter"] == number]
    lines += ["", "## Checks and corrections", "",
              "The [engineering workflow](../.github/workflows/engineering.yml) runs every notebook from the first cell "
              "to the last with Python 3.12 and Python 3.13 on Linux. Please report a problem through "
              "[GitHub Issues](https://github.com/knowlytix/modeva-core/issues)."]
    return "\n".join(lines) + "\n"


def build(root):
    files = {CATALOG: catalog_text(root), README: readme_text()}
    for name, text in files.items():
        (root / name).write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote the catalog and the README for {len(LABS)} notebooks.")


def check(root):
    try:
        import nbformat  # noqa: F401
    except ImportError:
        raise SystemExit("Install nbformat to check the notebooks.")
    problems = [f"{lab['path']}: {problem}" for lab in LABS for problem in notebook_problems(root, lab)]
    for path in sorted((root / "engineering").rglob("*")):
        name = path.relative_to(root).as_posix()
        if path.is_symlink():
            problems.append(f"{name}: replace the symbolic link with a file")
        elif path.is_file() and name not in {*PATHS, README, CATALOG}:
            problems.append(f"{name}: not part of the engineering companion")
    readme = readme_text()
    problems += [f"{README}: {problem}" for problem in text_problems(readme) + link_problems(readme)]
    problems += [f"{README}: broken link {target}" for target in MARKDOWN_LINK.findall(readme)
                 if not target.startswith("https://") and target != "catalog.json"
                 and not (root / "engineering" / target).is_file()]
    if not problems:
        problems = [f"{name}: run the build command to update this file"
                    for name, text in ((CATALOG, catalog_text(root)), (README, readme))
                    if not (root / name).is_file() or (root / name).read_bytes() != text.encode("utf-8")]
    if problems:
        raise SystemExit("\n".join(problems))
    print(f"{len(LABS)} notebooks, the catalog and the README are consistent.")


# ---------------------------------------------------------------- execution

def execute(root, path):
    """Run one notebook with this interpreter as its kernel."""
    import nbformat
    from nbclient import NotebookClient
    from nbclient.exceptions import CellExecutionError, CellTimeoutError, DeadKernelError

    notebook = nbformat.read(root / path, as_version=4)
    notebook.cells.insert(0, nbformat.v4.new_code_cell(GUARD))
    with tempfile.TemporaryDirectory() as folder:
        client = NotebookClient(notebook, timeout=120, kernel_name="python3", allow_errors=False,
                                force_raise_errors=True, resources={"metadata": {"path": folder}})
        try:
            client.execute()
        except (CellExecutionError, CellTimeoutError, DeadKernelError) as error:
            raise SystemExit(f"{path}: {error}")
    if missed := [cell.id for cell in notebook.cells
                  if cell.cell_type == "code" and cell.source.strip() and cell.execution_count is None]:
        raise SystemExit(f"{path}: these cells did not run: {missed}")


def run_one(root, path):
    """Start a separate process with its own home folder, so that notebooks share no files or settings."""
    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="engineering-") as home:
        # Pass on only what the kernel needs, so that no token or personal setting reaches a notebook.
        env = {name: os.environ[name] for name in ("SYSTEMROOT", "LANG") if name in os.environ}
        env |= {"PATH": os.pathsep.join([str(Path(sys.executable).parent), os.defpath]), "HOME": home,
                "USERPROFILE": home}
        done = subprocess.run([sys.executable, "-I", __file__, "--root", str(root), "execute", path], env=env, cwd=home,
                              text=True, encoding="utf-8", errors="replace", stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT)
    if done.returncode:
        print(done.stdout, flush=True)
    print(f"{'FAIL' if done.returncode else 'ok'}  {path}  {time.monotonic() - started:.0f} s", flush=True)
    return done.returncode == 0


def run(root, paths, jobs):
    if sys.implementation.name != "cpython" or sys.version_info[:2] not in PYTHONS:
        raise SystemExit("Run the notebooks with CPython 3.12 or 3.13.")
    with ThreadPoolExecutor(jobs) as pool:
        passed = list(pool.map(lambda path: run_one(root, path), paths))
    if not all(passed):
        raise SystemExit(f"{passed.count(False)} of {len(paths)} notebooks failed.")
    print(f"{len(paths)} notebooks ran without an error on Python {sys.version.split()[0]}.")


def chapter_range(text):
    match = re.fullmatch(r"(\d+)(?:-(\d+))?", text)
    first, last = (int(match[1]), int(match[2] or match[1])) if match else (0, 0)
    if not 1 <= first <= last <= len(CHAPTERS):
        raise argparse.ArgumentTypeError("use one chapter or a range such as 1-4")
    return range(first, last + 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2], help="repository to read")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("build")
    commands.add_parser("check")
    runner = commands.add_parser("run")
    runner.add_argument("--chapters", type=chapter_range, default=chapter_range(f"1-{len(CHAPTERS)}"))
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
