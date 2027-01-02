# Publishing MoDeVa Core

The [publishing workflow](../.github/workflows/publish.yml) copies prebuilt wheels from a reviewed GitHub release to TestPyPI and then to PyPI. It never builds a package or imports a wheel.

## One-time setup

The GitHub environments below allow only the `main` branch. The release operator starts each upload manually.

1. Sign in to [TestPyPI](https://test.pypi.org/account/login/) and [PyPI](https://pypi.org/account/login/). Each site has its own account. Verify your email and configure two-factor authentication on each.
2. Open the [TestPyPI publishing form](https://test.pypi.org/manage/account/publishing/) or the [PyPI publishing form](https://pypi.org/manage/account/publishing/).
3. Under **Add a new pending publisher**, choose **GitHub**. Enter `knowlytix` for Owner, `modeva-core` for Repository name and `publish.yml` for Workflow name.
4. Register the first three rows in the table, one at a time, on each site. A personal account can have [at most three pending publishers](https://github.com/pypi/warehouse/blob/7dc151045aed016c70239bed93aee5b565e17406/warehouse/accounts/views.py#L2011-L2028) at once. For a project that already exists, use its own Publishing page.
5. Start the upload for the appropriate index as described below. Once the first native project appears under **Projects with active publishers**, refresh the publishing page. Add the fourth row for `modeva-core` on that same index. Keep all active publishers in place. Repeat this step when publishing to the other index.
6. If the umbrella job has already stopped with `invalid-publisher`, check that the fourth row is saved with the correct environment. Use **Re-run failed jobs** on the original GitHub Actions run. The three successful native uploads are preserved.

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

2. Select a release tag and place its wheels in one new directory outside the repository. Each native package needs CPython 3.12 and 3.13 wheels for every target.

   | Tag | Targets | Total files including the umbrella |
   |---|---|---|
   | `core-0.1.0-linux-r2` | Linux ARM64 and x86-64 | 13 |
   | `core-0.1.0` | Linux ARM64, Linux x86-64 and Windows x86-64 | 19 |
   | `core-0.1.0.post1-r2` | Linux ARM64, Linux x86-64, Windows x64 and macOS 15 ARM64 | 25 |

   For the post-release, place the verified wheels from `core-0.1.0` and the six Apple Silicon builds listed in `releases/core-0.1.0.post1-r2/macos-inputs.sha256` in `$ORIGINALS`. Run `python -I .github/scripts/requirements_post.py "$ORIGINALS" "$work/dist"` to apply the post-release metadata and descriptions. The script compares each native payload with its original. All distributions exclude Python 3.13.5. Set `WHEELS="$work/dist"` for the checks below.

3. Run these commands from the repository root with Python 3.12 or later, where `WHEELS` is the absolute path of that directory.

   ```bash
   TAG=core-0.1.0.post1-r2
   mkdir -p "releases/$TAG"
   (cd "$WHEELS" && sha256sum -- *.whl) > "releases/$TAG/SHA256SUMS"
   python -m pip install twine==7.0.0 packaging==26.4
   python -I .github/scripts/core_release.py --manifest "releases/$TAG/SHA256SUMS" validate "$WHEELS"
   python -I -m twine check --strict "$WHEELS"/*.whl
   ```

4. Merge the manifest to `main`.
5. Create the GitHub release for the selected tag with exactly the wheels in its manifest. Any other uploaded asset stops the workflow.

Metadata must pass the current index rules. `License-File` requires metadata version 2.4 or later, and the PolyForm license expression is `LicenseRef-PolyForm-Internal-Use-1.0.0`. The `Private :: Do Not Upload` classifier must be absent.

## Release TFM separately

The `tfm-core-0.1.4` release contains eight `modeva-tfm-core` wheels for CPython 3.12 and 3.13 on Linux ARM64, Linux x86-64, Windows x64 and macOS 15 ARM64. It leaves the other three packages unchanged. `modeva-core` 0.1.0.post1 pins TFM 0.1.3.post1, so install TFM 0.1.4 in an environment without `modeva-core`.

Create the manifest and the GitHub release as described above. Add `releases/tfm-core-0.1.4/requirements.txt` with the release URL, digest and platform marker of each wheel. Then run [Publish Core wheels](https://github.com/knowlytix/modeva-core/actions/workflows/publish.yml) with `tfm-core-0.1.4` for `validate`, `testpypi` and `pypi` in that order. The workflow uploads only TFM. Run [Check TFM installation](https://github.com/knowlytix/modeva-core/actions/workflows/tfm-check.yml) with `github`, `testpypi` and `pypi` after the matching step.

## Publish

For the Apple Silicon release, run [Check Apple Silicon installation](https://github.com/knowlytix/modeva-core/actions/workflows/macos-check.yml) with `github` after creating the release, then with `testpypi` and `pypi` after each upload. Check both Python versions before advancing to the next index.

1. Run [Publish Core wheels](https://github.com/knowlytix/modeva-core/actions/workflows/publish.yml) from `main` with the selected release and `validate`. Review the results, then repeat with `testpypi`. The three native packages are uploaded and verified before the umbrella.
2. Test installation in a fresh environment with the runtime dependencies installed from the production index. Select the four distributions explicitly so pip fetches only the reviewed wheels from TestPyPI.

   ```bash
   python -m pip install --no-deps --only-binary=:all: --index-url https://test.pypi.org/simple/ modeva-core==0.1.0.post1 modeva-tfm-core==0.1.3.post1 modeva-gbdt-core==0.1.7.post1 modeva-gms-core==0.1.5.post1
   python -m pip check
   python examples/check_installation.py
   ```

3. Run the workflow again from `main` with the same release and `pypi`. Production starts after every TestPyPI file matches the manifest by name and SHA-256.

A failed run can be repeated with the same files. Existing files are skipped during upload, and the verification job then compares their hashes with the manifest. PyPI never accepts a replacement for an uploaded file name, so changed wheels need new versions, a new tag and matching updates to the workflow and validation script.
