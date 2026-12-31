# Publishing MoDeVa Core

The [publishing workflow](../.github/workflows/publish.yml) copies prebuilt wheels from the `core-0.1.0` GitHub release to TestPyPI and then to PyPI. It never builds a package or imports a wheel.

## One-time setup

The GitHub environments below allow only the `main` branch. The release operator starts each upload manually.

1. Sign in to [TestPyPI](https://test.pypi.org/account/login/) and [PyPI](https://pypi.org/account/login/). Each site has its own account. Verify your email and configure two-factor authentication on each.
2. Open the [TestPyPI publishing form](https://test.pypi.org/manage/account/publishing/) or the [PyPI publishing form](https://pypi.org/manage/account/publishing/).
3. Under **Add a new pending publisher**, choose **GitHub**. Enter `knowlytix` for Owner, `modeva-core` for Repository name and `publish.yml` for Workflow name.
4. Enter one project name and its environment from the table. Choose **Add**. Repeat for the other three projects on that site, then do the same on the other site. An account with existing projects can use the Publishing page of each project instead.

| Project | TestPyPI environment | PyPI environment |
|---|---|---|
| `modeva-tfm-core` | `testpypi-modeva-tfm-core` | `pypi-modeva-tfm-core` |
| `modeva-gbdt-core` | `testpypi-modeva-gbdt-core` | `pypi-modeva-gbdt-core` |
| `modeva-gms-core` | `testpypi-modeva-gms-core` | `pypi-modeva-gms-core` |
| `modeva-core` | `testpypi-modeva-core` | `pypi-modeva-core` |

The [first successful upload](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/) creates each project. A pending publisher does not reserve the project name. Keep account recovery codes private. The workflow uses short-lived credentials from GitHub.

## Prepare the release

1. Build the umbrella wheel from a temporary copy.

   ```bash
   work=$(mktemp -d)
   cp -r umbrella "$work/src"
   python -m pip install build==1.6.1
   python -m build --wheel --outdir "$work/dist" "$work/src"
   ```

2. Place the umbrella wheel and the 18 native wheels in one new directory outside the repository. Each native package needs CPython 3.12 and 3.13 wheels for `manylinux_2_28_x86_64`, `manylinux_2_28_aarch64` and `win_amd64`.
3. Run these commands from the repository root with Python 3.12 or later, where `WHEELS` is the absolute path of that directory.

   ```bash
   mkdir -p releases/core-0.1.0
   (cd "$WHEELS" && sha256sum -- *.whl) > releases/core-0.1.0/SHA256SUMS
   python -m pip install twine==7.0.0 packaging==26.4
   python -I .github/scripts/core_release.py --manifest releases/core-0.1.0/SHA256SUMS validate "$WHEELS"
   python -I -m twine check --strict "$WHEELS"/*.whl
   ```

4. Merge the manifest to `main`.
5. Create the published GitHub release `core-0.1.0` with exactly those 19 wheels as assets. Any other uploaded asset stops the workflow.

Metadata must pass the current index rules. `License-File` requires metadata version 2.4 or later, and the PolyForm license expression is `LicenseRef-PolyForm-Internal-Use-1.0.0`. The `Private :: Do Not Upload` classifier must be absent.

## Publish

1. Run **Publish Core wheels** from `main` with `testpypi`. The three native packages are uploaded and verified before the umbrella.
2. Test an installation from TestPyPI in a clean environment.
3. Run the workflow again from `main` with `pypi`. Production starts after every TestPyPI file matches the manifest by name and SHA-256.

A failed run can be repeated with the same files. Existing files are skipped during upload, and the verification job then compares their hashes with the manifest. PyPI never accepts a replacement for an uploaded file name, so changed wheels need new versions, a new tag and matching updates to the workflow and validation script.
