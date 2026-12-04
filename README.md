# Skin AI — AI-Powered Skin Lesion Classification

![Python](https://img.shields.io/badge/Python-3.11-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.19-orange)
![Vue.js](https://img.shields.io/badge/Vue.js-3-green)
![License](https://img.shields.io/badge/License-MIT-blue)

Skin AI is an educational web application that uses deep
learning to classify skin lesion images. It combines a
Flask REST API, a TensorFlow classification model, and
a Vue.js frontend.

## Features

- Image upload and preprocessing.
- Heuristic skin image validation.
- Classification into seven skin lesion categories.
- Prediction confidence scores.
- Responsive user interface.
- Configurable application logging.
- Automated unit testing and static code analysis.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | Vue.js, Tailwind CSS, Vite |
| Backend | Python 3.11, Flask |
| Machine Learning | TensorFlow 2.19, Keras 3.10 |
| Image Processing | OpenCV, Pillow, NumPy |
| Static Analysis | Ruff |
| Unit Testing | Pytest |
| Git Hooks | pre-commit |
| Documentation | pdoc |

## Project Structure

```text
Skin_AI/
├── backend/
│   ├── models/
│   ├── app.py
│   ├── skin_validation.py
│   └── requirements.txt
├── frontend/
├── tests/
│   └── test_skin_validation.py
├── .pre-commit-config.yaml
├── .gitignore
├── pyproject.toml
├── requirements-dev.txt
├── LICENSE
├── README.md
└── SUBMISSION.md
```

## Prerequisites

- Python 3.11 for backend execution.
- Python 3.13 for the development environment.
- Node.js 22.12 or later and npm for the frontend.
- Git.
- The trained Keras classification model.

The commands below are intended for Windows using Git Bash.

## Installation

Clone the repository:

```bash
git clone https://github.com/abeselom-gebremariam/Skin_AI.git
cd Skin_AI
```

### Backend Setup

Create and activate a Python 3.11 virtual environment:

```bash
py -3.11 -m venv venv
source venv/Scripts/activate
```

Install the backend dependencies:

```bash
python -m pip install -r backend/requirements.txt
python -m pip check
```

Ensure that the trained model is available at:

```text
backend/models/skin_lesion_model_final.keras
```

Model files are excluded by default from Git tracking.
The trained model must be obtained separately if it
is not available in the cloned repository.

Start the backend:

```bash
cd backend
python app.py
```

The API is available at:

http://localhost:5000

Check the model availability at:

http://localhost:5000/health

### Frontend Setup

Open a separate terminal from the project root:

```bash
cd frontend
npm ci
npm run dev
```

Open the local URL displayed by Vite.

Ensure that the frontend API configuration points to
the running backend when testing local predictions.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend status |
| GET | `/health` | Model availability |
| POST | `/predict` | Image classification |

Example prediction request:

```bash
curl -X POST -F "file=@image.jpg" http://localhost:5000/predict
```

The prediction endpoint accepts an image through a
multipart form field named `file`.

## Development Setup

From the project root, create a separate environment
for the software development tools:

```bash
py -3.13 -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements-dev.txt
```

### Static Code Analysis

Ruff checks Python style violations, unused imports,
undefined names, and import ordering.

```bash
python -m ruff check backend tests
```

Automatically fix supported issues:

```bash
python -m ruff check backend tests --fix
```

### Pre-commit Hooks

Install the automatic Git hook:

```bash
pre-commit install
```

Run the checks manually:

```bash
pre-commit run --all-files
```

The official Ruff pre-commit hook automatically installs
Ruff in an isolated environment. The development virtual
environment does not need to be active during commits,
provided the pre-commit installation remains available.

### Unit Testing

Execute the automated tests:

```bash
python -m pytest -v
```

Alternatively, run:

```bash
pytest -v
```

The Python import path is configured in `pyproject.toml`
to support both execution methods.

The test suite contains eight unit tests covering
skin validation decisions and boundary conditions.

These tests run independently of the TensorFlow model.


### Logging

The backend supports five logging levels:

| Level | Purpose |
|---|---|
| DEBUG | Image preprocessing details |
| INFO | Model initialization |
| WARNING | Invalid upload requests |
| ERROR | Prediction processing failures |
| CRITICAL | Model loading failures |

With the backend environment activated, run:

```bash
cd backend
LOG_LEVEL=DEBUG python app.py
```

The default logging level is INFO.

## Tutorial

A step-by-step tutorial demonstrates how to use the
skin validation module, interpret validation results,
and execute automated tests.

See the [Skin AI Tutorial](docs/tutorials/tutorial.md).

## Limitations

- Image validation relies on heuristic decision rules.
- Prediction quality depends on the trained model
  and the quality of the uploaded image.
- Unit tests verify software logic, not clinical accuracy.

## Reference Documentation

Reference documentation is automatically generated from
Python docstrings using pdoc.

To generate the documentation, activate the development
environment and run:

```bash
pdoc --docformat google backend/skin_validation.py -o docs/reference
```

Open [index.html](docs/reference/index.html) locally to
browse the generated reference documentation.


## Medical Disclaimer

Skin AI is intended for educational and research
purposes only. It is not a clinically validated medical
diagnostic tool and must not replace professional
medical advice, diagnosis, or treatment.

## License

The original source code is distributed under the
[MIT License](LICENSE).

Third-party dependencies, datasets, and model assets
remain subject to their respective licenses.

## Author

Abeselom Tesfay Gebremariam

[GitHub](https://github.com/abeselom-gebremariam)

## Academic Coursework

The software engineering improvements and supporting
evidence are documented in [SUBMISSION.md](SUBMISSION.md).
