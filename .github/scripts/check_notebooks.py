"""Check, list and run the public notebooks.

    python -I .github/scripts/check_notebooks.py check
    python -I .github/scripts/check_notebooks.py catalog
    python -I .github/scripts/check_notebooks.py run [--package gbdt] [--notebook PATH] [--jobs 2]

``check`` reads the files without running them. ``catalog`` rewrites the tables in notebooks/README.md from the
notebook metadata. ``run`` executes each notebook, including its own %pip cell, in a new virtual environment.
"""

import argparse
import ast
import json
import os
import re
import subprocess
import sys
import sysconfig
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SLUGS = {
    "core": ["Getting_Started"],
    "gbdt": ["interpretable-boosting", "interaction-selection", "monotonicity", "reference-contrasts",
             "mixture-of-experts", "model-diagnostics"],
    "tfm": ["context-selection", "random-blocks", "functional-anova", "weakness-detection", "distribution-shift",
            "decision-policies"],
    "gms": ["graph-construction", "provenance", "geometric-memory", "calibration", "answer-verification",
            "test-generation"],
}
NOTEBOOKS = {
    f"notebooks/{slug}.ipynb" if package == "core" else f"notebooks/{package}/{slug}.ipynb": package
    for package, slugs in SLUGS.items() for slug in slugs
}
VERSIONS = {"modeva-core": "0.1.0", "modeva-gbdt-core": "0.1.7", "modeva-tfm-core": "0.1.3", "modeva-gms-core": "0.1.5"}
GITHUB = "https://github.com/knowlytix/modeva-core/blob/main/"
COLAB = "https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/"
BADGE = "https://colab.research.google.com/assets/colab-badge.svg"
DOCS = "https://knowlytix.ai/docs/"

SETUP = re.compile(r"%pip install -q modeva-core==0\.1\.0(?: [A-Za-z0-9_.-]+==[0-9][0-9A-Za-z.]*)*")
URL = re.compile(r"https?://[^\s)\"'<>\]`\\]+")
MARKDOWN_LINK = re.compile(r"\]\(([^)\s]+)\)")
PRIVATE = {
    "a home directory": re.compile(r"(?:/home/|/Users/|/root/|[A-Za-z]:\\+Users\\)"),
    "an email address": re.compile(r"[\w.+-]+@[\w-]+\.[A-Za-z]{2,}"),
    "a credential": re.compile(r"gh[pousr]_\w{20,}|github_pat_\w{20,}|\bsk-[\w-]{20,}|\bhf_\w{20,}|AKIA[0-9A-Z]{16}|"
                               r"pypi-[\w-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY"),
}


def link_problems(text):
    """Return the links that leave the published locations of this project."""
    problems = []
    for url in {u.rstrip(".,;:") for u in URL.findall(text)}:
        if url.startswith("http://"):
            problems.append(f"use https: {url}")
        elif "colab.research.google.com" in url and url != BADGE:
            if not url.startswith(COLAB) or url.removeprefix(COLAB) not in NOTEBOOKS:
                problems.append(f"unknown Colab link: {url}")
        elif url.startswith("https://github.com/knowlytix/modeva-core/blob/"):
            path = url.removeprefix(GITHUB).split("#")[0]
            if not url.startswith(GITHUB) or not (path in NOTEBOOKS or (ROOT / path).is_file()):
                problems.append(f"unknown repository link: {url}")
        elif url.startswith("https://github.com/knowlytix/") and not url.startswith(
                "https://github.com/knowlytix/modeva-core"):
            problems.append(f"link to another repository: {url}")
        elif re.match(r"https://(?:www\.)?knowlytix\.ai/docs", url) and not re.match(
                rf"{re.escape(DOCS)}(?:(?:gbdt|tfm|gms)/)?(?:[?#]|$)", url):
            problems.append(f"unknown documentation link: {url}")
    return problems


def check_notebook(path, package):
    import nbformat

    file = ROOT / path
    if not file.is_file():
        return ["the file is missing"]
    raw = file.read_text(encoding="utf-8")
    try:
        notebook = nbformat.from_dict(nbformat.reader.reads(raw))
        nbformat.validate(notebook)
    except Exception as error:
        return [f"invalid notebook: {str(error).splitlines()[0]}"]

    # nbformat repairs repeated ids with a warning, so read them from the file itself.
    ids = [cell.get("id") for cell in json.loads(raw)["cells"]]
    if None in ids or len(set(ids)) != len(ids):
        return ["give every cell its own id"]
    problems = [f"contains {name}" for name, pattern in PRIVATE.items() if pattern.search(raw)]
    if (notebook.nbformat, notebook.nbformat_minor) != (4, 5):
        problems.append("use notebook format 4.5")
    if extra := set(notebook.metadata) - {"kernelspec", "language_info", "modeva", "colab"}:
        problems.append(f"remove the metadata {sorted(extra)}")
    if notebook.metadata.get("kernelspec", {}).get("name", "python3") != "python3":
        problems.append("use the python3 kernel")

    info = notebook.metadata.get("modeva", {})
    apis = info.get("apis")
    for key in ("title", "summary"):
        if not isinstance(info.get(key), str) or not info[key].strip() or re.search(r"[|\n]", info[key]):
            problems.append(f"metadata.modeva.{key} must be one line of text")
    if info.get("package") != package:
        problems.append(f"metadata.modeva.package must be {package!r}")
    if not isinstance(apis, list) or not apis or len(set(apis)) != len(apis) or not all(
            re.fullmatch(r"modeva_(?:gbdt|tfm|gms)(?:\.\w+)+", str(api)) for api in apis):
        problems.append("metadata.modeva.apis must list distinct public import paths")
        apis = []

    code = [cell for cell in notebook.cells if cell.cell_type == "code"]
    for cell in code:
        if cell.outputs or cell.execution_count is not None:
            problems.append(f"clear the outputs of cell {cell.id}")
    for cell in notebook.cells:
        if set(cell.metadata) - {"tags", "id"}:
            problems.append(f"remove the metadata of cell {cell.id}")
    setup = [cell.source for cell in code if re.search(r"^\s*[%!]", cell.source, re.M)]
    if len(setup) != 1 or not SETUP.fullmatch(setup[0].strip()):
        problems.append("use one setup cell with a single %pip line and exact versions")

    source = "\n\n".join(cell.source for cell in code if cell.source not in setup)
    try:
        tree = ast.parse(source)
    except SyntaxError as error:
        return problems + [f"invalid code: {error}"]
    # An assertion on a constant would always pass.
    if not any(isinstance(node, ast.Assert) and any(isinstance(part, ast.Name) for part in ast.walk(node.test))
               for node in ast.walk(tree)):
        problems.append("add an assertion about a result")
    if not re.search(r"sys\.version_info|python_version", source):
        problems.append("check the Python version")
    used = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)} | {
        node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute)} | {
        alias.name for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) for alias in node.names}
    for api in apis:
        if api.rsplit(".", 1)[1] not in used:
            problems.append(f"{api} is listed but not used")

    text = "\n\n".join(cell.source for cell in notebook.cells)
    hub = DOCS if package == "core" else f"{DOCS}{package}/"
    if hub not in text:
        problems.append(f"link to {hub}")
    return problems + link_problems(text)


def catalog_tables():
    import nbformat

    tables = {}
    for package in SLUGS:
        rows = ["| Notebook | Topic | Open |", "|---|---|---|"]
        for path in (p for p, owner in NOTEBOOKS.items() if owner == package):
            info = nbformat.read(ROOT / path, as_version=4).metadata["modeva"]
            rows.append(f"| {info['title']} | {info['summary']} | [Colab]({COLAB}{path}) · [GitHub]({GITHUB}{path}) |")
        tables[package] = "\n".join(rows)
    return tables


def fill_catalog(text):
    for package, table in catalog_tables().items():
        start, end = f"<!-- notebooks:{package} -->", f"<!-- /notebooks:{package} -->"
        if text.count(start) != 1 or text.count(end) != 1:
            raise SystemExit(f"notebooks/README.md needs one pair of {start} markers.")
        before, rest = text.split(start)
        text = f"{before}{start}\n{table}\n{end}{rest.split(end)[1]}"
    return text


def check():
    found = {p.relative_to(ROOT).as_posix() for p in (ROOT / "notebooks").rglob("*.ipynb")
             if ".ipynb_checkpoints" not in p.parts}
    problems = [f"{path}: not in the list of notebooks" for path in sorted(found - set(NOTEBOOKS))]
    for path, package in NOTEBOOKS.items():
        problems += [f"{path}: {problem}" for problem in check_notebook(path, package)]
    for name in ("README.md", "notebooks/README.md"):
        text = (ROOT / name).read_text(encoding="utf-8")
        problems += [f"{name}: {problem}" for problem in link_problems(text)]
        problems += [f"{name}: contains {label}" for label, pattern in PRIVATE.items() if pattern.search(text)]
        for target in MARKDOWN_LINK.findall(text):
            if not re.match(r"https?://|#", target) and not (ROOT / name).parent.joinpath(
                    target.split("#")[0]).exists():
                problems.append(f"{name}: broken link {target}")
    if not problems:
        text = (ROOT / "notebooks/README.md").read_text(encoding="utf-8")
        if fill_catalog(text) != text:
            problems.append("notebooks/README.md: run the catalog command to update the tables")
    if problems:
        raise SystemExit("\n".join(problems))
    print(f"{len(NOTEBOOKS)} notebooks and the directory are consistent.")


def execute(path):
    """Run one notebook with this interpreter as its kernel, then check what was installed."""
    import nbformat
    from importlib import import_module, invalidate_caches
    from importlib.metadata import version
    from pkgutil import resolve_name
    from nbclient import NotebookClient
    from nbclient.exceptions import CellExecutionError

    notebook = nbformat.read(ROOT / path, as_version=4)
    with tempfile.TemporaryDirectory() as folder:
        client = NotebookClient(notebook, timeout=900, kernel_name="python3", resources={"metadata": {"path": folder}})
        try:
            client.execute()
        except CellExecutionError as error:
            raise SystemExit(f"{path}: {error}")
    invalidate_caches()
    for name, expected in VERSIONS.items():
        if version(name) != expected:
            raise SystemExit(f"{path}: expected {name} {expected}, found {version(name)}")
    for package in ("modeva_gbdt", "modeva_tfm", "modeva_gms"):
        if not hasattr(import_module(package), "__compiled__"):
            raise SystemExit(f"{path}: {package} is not a compiled release")
    for api in notebook.metadata["modeva"]["apis"]:
        # The last parts may be a class and its method.
        try:
            resolve_name(api)
        except (ImportError, AttributeError) as error:
            raise SystemExit(f"{path}: {api} is not available ({error})")


def run_clean(path):
    """Run one notebook in its own environment, so that it cannot rely on the packages of another one."""
    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="notebook-") as folder:
        home, venv = Path(folder, "home"), Path(folder, "venv")
        home.mkdir()
        subprocess.run([sys.executable, "-I", "-m", "venv", venv], check=True)
        python = venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        site = subprocess.run([python, "-I", "-c", "import sysconfig; print(sysconfig.get_path('purelib'))"],
                              check=True, capture_output=True, text=True).stdout.strip()
        # The Jupyter tools and CPU build of PyTorch come from the calling environment.
        tools = sysconfig.get_path("purelib")
        Path(site, "tools.pth").write_text(f"import site; site.addsitedir({tools!r})\n", encoding="utf-8")
        # Pass on only what the kernel needs, so that no token or personal setting reaches a notebook.
        keep = ("PIP_CACHE_DIR", "PIP_INDEX_URL", "SYSTEMROOT", "LANG", "OMP_NUM_THREADS")
        env = {name: os.environ[name] for name in keep if name in os.environ}
        # Without PIP_NO_COMPILE, pip compiles every installed module instead of the imported ones.
        env |= {"PATH": os.pathsep.join([str(python.parent), os.defpath]), "HOME": str(home),
                "USERPROFILE": str(home), "PIP_DISABLE_PIP_VERSION_CHECK": "1", "PIP_NO_COMPILE": "1",
                "CUDA_VISIBLE_DEVICES": "", "HF_HUB_OFFLINE": "1", "MPLBACKEND": "agg"}
        done = subprocess.run([python, "-I", __file__, "execute", path], env=env, cwd=home, text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if done.returncode:
        print(done.stdout, flush=True)
    print(f"{'FAIL' if done.returncode else 'ok'}  {path}  {time.monotonic() - started:.0f} s", flush=True)
    return done.returncode == 0


def run(paths, jobs):
    if any(_installed(name) for name in VERSIONS):
        raise SystemExit("Run this command from an environment without the MoDeVa packages.")
    with ThreadPoolExecutor(jobs) as pool:
        passed = list(pool.map(run_clean, paths))
    if not all(passed):
        raise SystemExit(f"{passed.count(False)} of {len(paths)} notebooks failed.")


def _installed(name):
    from importlib.metadata import PackageNotFoundError, version
    try:
        return bool(version(name))
    except PackageNotFoundError:
        return False


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check")
    commands.add_parser("catalog")
    runner = commands.add_parser("run")
    runner.add_argument("--package", choices=SLUGS)
    runner.add_argument("--notebook", action="append", choices=NOTEBOOKS, metavar="PATH")
    runner.add_argument("--jobs", type=int, default=1, help="notebooks to run at the same time")
    commands.add_parser("execute").add_argument("path", choices=NOTEBOOKS)
    args = parser.parse_args()
    if args.command == "check":
        check()
    elif args.command == "catalog":
        file = ROOT / "notebooks/README.md"
        file.write_text(fill_catalog(file.read_text(encoding="utf-8")), encoding="utf-8")
    elif args.command == "run":
        run(args.notebook or [p for p, owner in NOTEBOOKS.items() if args.package in (None, owner)], args.jobs)
    else:
        execute(args.path)


if __name__ == "__main__":
    main()
