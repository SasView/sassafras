# Installation

You need Python 3.10 or newer. A separate environment is recommended:

```bash
python -m venv sassafras-env
source sassafras-env/bin/activate      # Windows: sassafras-env\Scripts\activate
pip install sassafras
sassafras --check
```

`sassafras --check` compiles a model, evaluates it once and prints a summary with the package
versions. If it prints JSON and no error, everything needed for plotting and modelling works.

Fitting (BUMPS) and notebook export (IQuana, JupyterLab) are included; there are no extras to add.

## C compiler

sasmodels compiles each model the first time you use it, which takes a second or two.

* **macOS:** `xcode-select --install`
* **Linux:** install `gcc` from your package manager, if it is missing.
* **Windows:** sasmodels uses the TinyCC compiler that it installs through pip. Sassafras is tested
  automatically on Linux and macOS only, so please
  [report](https://github.com/SasView/sassafras/issues) any Windows problems.

## Curve library for Guess

On first start, sassafras downloads a curve library of about 290 MB in the background. Only
[Guess](guess.md) needs it; everything else works straight away. To skip the download, start with
`sassafras --no-fetch`.

## Machines without internet access

Do this **before** the beamtime, while the machine is online:

```bash
pip install sassafras
python -m sassafras.library fetch
sassafras --check
```

If the machine is never online, fetch the library on another one and copy its
[data folder](reference.md#files-and-folders) across.

## Upgrading

```bash
pip install -U sassafras
```

The curve library is kept outside the package, so an upgrade does not download it again. See the
[changelog](https://github.com/SasView/sassafras/blob/main/CHANGELOG.md) for what is new.
