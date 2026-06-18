# UDKM Plotstyle

Tiny package for applying the packaged Matplotlib style sheet.

## Installation

### Requirements

- Python 3.11 or higher

### Setup

In your project venv, install the latest release with pip (requires an SSH key with access to GitUP):
```bash
pip install git+https://gitup.uni-potsdam.de/udkm/tools/udkm_plotstyle@main
```
Or use the public GitHub mirror:
```bash
pip install git+https://github.com/cowalz/udkm_plotstyle@main
```
For a fixed previous version, replace `main` with the desired version tag, e.g. `1.0.0`.

This installs the `udkm_plotstyle` package along with all runtime dependencies:
- ipykernel
- matplotlib

## Usage

```python
import udkm_plotstyle

udkm_plotstyle.activate()
```

This loads [udkm_plotstyle/plotstyle.mplstyle](udkm_plotstyle/plotstyle.mplstyle) from the installed package.
