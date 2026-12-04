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
python -m ruff check backend tests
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
- [Final static analysis configuration](https://github.com/abeselom-gebremariam/Skin_AI/blob/main/pyproject.toml)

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

The official Ruff pre-commit hook automatically installs
Ruff in an isolated environment. No active project virtual
environment is required, provided the pre-commit installation
remains available.

### Manual Verification

```bash
pre-commit run --all-files
```

### Results

The original local hook was tested in three scenarios:

- Incorrect code: the hook detected errors and failed.
- Clean code: the hook passed successfully.
- Git commit: Ruff executed automatically and passed.

### Proof

- [Original pre-commit configuration](https://github.com/abeselom-gebremariam/Skin_AI/blob/228ff77/.pre-commit-config.yaml)
- [Implementation commit](https://github.com/abeselom-gebremariam/Skin_AI/commit/228ff77)
- [Final pre-commit configuration](https://github.com/abeselom-gebremariam/Skin_AI/blob/main/.pre-commit-config.yaml)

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
- [Logging implementation commit](https://github.com/abeselom-gebremariam/Skin_AI/commit/25f4bc2)

## 4. Relevant Unit Testing

Pytest is used to verify the skin validation decision
logic extracted from the backend into an independent
and reusable function.

The tests cover:

- Skin pattern acceptance.
- Animal pattern rejection.
- Object pattern detection.
- Absence of skin tones.
- Limited skin detection.
- Unclear image patterns.
- Skin confidence boundary conditions.
- Edge density boundary conditions.

### Execution

```bash
python -m pytest -v
```

Alternatively:

```bash
pytest -v
```

Both execution methods are supported through the
Python import path configuration in `pyproject.toml`.

### Results

All eight unit tests passed successfully.

```text
8 passed in 1.35s
```

The tests verify application decision rules independently
of the TensorFlow model. They do not measure medical
diagnostic accuracy.

### Proof

- [Unit tests](https://github.com/abeselom-gebremariam/Skin_AI/blob/main/tests/test_skin_validation.py)
- [Tested function](https://github.com/abeselom-gebremariam/Skin_AI/blob/main/backend/skin_validation.py)
- [Backend integration](https://github.com/abeselom-gebremariam/Skin_AI/blob/main/backend/app.py)

## 5. Debugging Demonstration

Visual Studio Code and the Python Debugger extension
were used to demonstrate advanced debugging techniques
on the Skin AI validation module.

### Debugging Techniques

- Conditional breakpoint using `skin_confidence > 0.25`.
- Call stack inspection between the unit test and the
  validation function.
- Watch expression to evaluate the acceptance condition.
- Runtime variable modification without changing the
  source code.

### Demonstration Results

During debugging, the value of `skin_confidence` was
changed from 0.65 to 0.05.

This changed the validation result from `skin` to
`no_skin_tones`, intentionally causing the selected
unit test to fail.

### Improvement Since Session 2

Compared with Session 2, this demonstration uses
conditional breakpoints, call stack inspection,
watch expressions, and runtime variable modification
to investigate program behavior more effectively.

### Proof

- [Debugging video](debugging.mp4)
  (included in the submission ZIP).
- [Debugged function](https://github.com/abeselom-gebremariam/Skin_AI/blob/main/backend/skin_validation.py)
- [Unit test](https://github.com/abeselom-gebremariam/Skin_AI/blob/main/tests/test_skin_validation.py)

## 6. License

The original source code of Skin AI is licensed under
the MIT License.

This license was selected because it permits users to
use, modify, and distribute the software, provided that
the original copyright and license notices are retained.

Third-party dependencies, datasets, and model assets
remain subject to their respective licenses.

### Proof

- [MIT License](https://github.com/abeselom-gebremariam/Skin_AI/blob/main/LICENSE)

## 7. Canonical README

The README provides an overview of the project and
instructions for installing, configuring, running,
and maintaining the application.

It includes:

- Project description and features.
- Technology stack and project structure.
- Prerequisites and dependency installation.
- Backend and frontend execution instructions.
- API endpoints and usage examples.
- Static code analysis and pre-commit setup.
- Unit testing and logging instructions.
- Project limitations and licensing information.

### Proof

- [README.md](https://github.com/abeselom-gebremariam/Skin_AI/blob/main/README.md)

## 8. Code Documentation and Reference Documentation

Python docstrings document the responsibilities,
parameters, and return values of backend functions.

Reference documentation for the skin validation module
was generated automatically using pdoc 15.0.4.

### Generation Command

```bash
pdoc --docformat google backend/skin_validation.py -o docs/reference
```

### Verification

The HTML reference documentation was successfully
generated. All eight unit tests passed after the
documentation changes.

### Proof

- [Documented backend](https://github.com/abeselom-gebremariam/Skin_AI/blob/main/backend/app.py)
- [Documented validation module](https://github.com/abeselom-gebremariam/Skin_AI/blob/main/backend/skin_validation.py)
- [Generated reference documentation](https://github.com/abeselom-gebremariam/Skin_AI/tree/main/docs/reference)

## 9. Project Tutorial

A dedicated tutorial provides step-by-step instructions
for using the Skin AI image validation module.

The tutorial covers environment setup, accepted and
rejected image patterns, boundary conditions, unit
testing, static code analysis, and reference
documentation generation.

The examples can be executed independently of the
trained TensorFlow model.

### Proof

- [Project tutorial](https://github.com/abeselom-gebremariam/Skin_AI/blob/main/docs/tutorials/tutorial.md)

## 10. Manual GitHub Release

A versioned release was manually created and published
using the GitHub Releases interface.

The release summarizes the software engineering
improvements, including static analysis, automated
Git hooks, logging, unit testing, licensing,
documentation, and the project tutorial.

### Release Information

- Version: v1.1.0
- Target branch: main
- Release method: Manual publication through GitHub

### Proof

- [Skin AI v1.1.0 Release](https://github.com/abeselom-gebremariam/Skin_AI/releases/tag/v1.1.0)
