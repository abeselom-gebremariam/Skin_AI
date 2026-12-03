# TFSD — Course 5 Assignment

**Student:** Abeselom Tesfay Gebremariam  
**Project:** Skin AI  
**Scope:** Python backend  
**Repository:** https://github.com/abeselom-gebremariam/Skin_AI

## 1. Static Code Analysis

Ruff is used to perform static code analysis on the Python
backend. The configuration checks unused imports, undefined
names, import ordering, and Python style violations.

### Installation

```bash
python -m pip install -r requirements-dev.txt
```

### Execution

```bash
python -m ruff check backend
```

### Results

The initial analysis identified 24 issues. All issues were
resolved, and the final analysis returned:

```
All checks passed!
```

### Proof

- [Configuration file](https://github.com/abeselom-gebremariam/Skin_AI/blob/9948125/pyproject.toml)
- [Development dependencies](https://github.com/abeselom-gebremariam/Skin_AI/blob/9948125/requirements-dev.txt)
- [Implementation commit](https://github.com/abeselom-gebremariam/Skin_AI/commit/9948125)

## 2. Automatic Static Analysis with Pre-commit Hooks

Pre-commit is configured to automatically execute Ruff
before every Git commit. If static analysis detects errors,
the commit is blocked until the issues are resolved.

### Setup

Activate the Python virtual environment and execute:

```bash
python -m pip install -r requirements-dev.txt
pre-commit install
```

Keep the virtual environment activated when committing.

### Manual Verification

```bash
pre-commit run --all-files
```

### Results

The hook was tested in three scenarios:

- Incorrect code: the hook detected errors and failed.
- Clean code: the hook passed successfully.
- Git commit: Ruff executed automatically and passed.

### Proof

- [Pre-commit configuration](https://github.com/abeselom-gebremariam/Skin_AI/blob/228ff77/.pre-commit-config.yaml)
- [Implementation commit](https://github.com/abeselom-gebremariam/Skin_AI/commit/228ff77)
## 3. Relevant Logging

The Python logging module is integrated into the backend
to record relevant application events at five severity levels.

| Level | Application event |
|---|---|
| DEBUG | Decoded image dimensions |
| INFO | TensorFlow model loading and successful initialization |
| WARNING | Missing or empty image upload |
| ERROR | Prediction processing failure with traceback |
| CRITICAL | TensorFlow model loading failure |

The logging level is configurable through the LOG_LEVEL
environment variable.

### Execution

```bash
cd backend
LOG_LEVEL=DEBUG python app.py
```

### Verification

Static analysis passed successfully.
The backend was started and the health endpoint confirmed
successful model loading.

### Proof

- [Logging implementation](https://github.com/abeselom-gebremariam/Skin_AI/blob/main/backend/app.py)
