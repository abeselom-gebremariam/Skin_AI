# Tutorial: Using Skin AI Image Validation

## Introduction

This tutorial demonstrates how to use the Skin AI image
validation module to evaluate image patterns and understand
the decision rules used before classification.

The validation rules can be executed independently of
the trained TensorFlow model.

## Learning Objectives

By completing this tutorial, you will learn how to:

- Set up the development environment.
- Execute the skin validation function.
- Interpret validation results.
- Run automated unit tests.

## 1. Set Up the Project

Clone the repository:

```bash
git clone https://github.com/abeselom-gebremariam/Skin_AI.git
cd Skin_AI
```

Create and activate a virtual environment using Python 3.13
on Windows with Git Bash:

```bash
py -3.13 -m venv .venv
source .venv/Scripts/activate
```

Install the development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

## 2. Understand the Validation Function

The `classify_skin_pattern()` function is located in
`backend/skin_validation.py`.

It accepts three parameters:

| Parameter | Description |
|---|---|
| skin_confidence | Estimated proportion of skin-like colors |
| edge_density | Proportion of detected image edges |
| texture_variance | Measurement of image texture |

These parameters are calculated during image processing
in the backend.

## 3. Evaluate an Accepted Pattern

From the project root, open the Python interpreter:

```bash
python
```

Import the validation function:

```python
from backend.skin_validation import classify_skin_pattern
```

Evaluate a pattern with high skin confidence and low
edge density:

```python
result = classify_skin_pattern(0.65, 0.05, 100)
print(result)
```

Expected output:

```text
skin
```

The pattern satisfies the acceptance condition and would
be accepted by the application's heuristic validation.

## 4. Evaluate a Rejected Pattern

Execute:

```python
result = classify_skin_pattern(0.05, 0.18, 200)
print(result)
```

Expected output:

```text
animal_pattern
```

The combination of low skin confidence and high edge
density causes the pattern to be rejected.

## 5. Explore a Boundary Condition

Execute:

```python
result = classify_skin_pattern(0.25, 0.05, 100)
print(result)
```

Expected output:

```text
unclear
```

The acceptance rule requires skin confidence to be
strictly greater than 0.25.

Exit the Python interpreter:

```python
exit()
```

## 6. Run Automated Unit Tests

Execute:

```bash
python -m pytest -v
```

The test suite verifies eight scenarios, including
accepted patterns, rejected patterns, and boundary
conditions.

Expected result:

```text
8 passed
```

## 7. Check Code Quality

Run static code analysis:

```bash
python -m ruff check backend tests
```

Expected output:

```text
All checks passed!
```

## 8. Explore the Reference Documentation

Generate the reference documentation:

```bash
pdoc --docformat google backend/skin_validation.py -o docs/reference
```

Open `docs/reference/index.html` in a web browser.

The documentation describes the validation function,
its parameters, and its return values.

## Conclusion

You have successfully explored the Skin AI validation
rules, tested different input scenarios, executed
automated tests, and generated reference documentation.

These validation rules are heuristic and are not intended
to establish a medical diagnosis or clinical accuracy.
