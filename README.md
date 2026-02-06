# ETA Model API

Minimal example API that loads a model from `model.json` and exposes a prediction endpoint.

Getting started

- Create and activate a virtual environment (optional but recommended):

```bash
python -m venv .venv
.venv\Scripts\activate
```

- Install dependencies:

```bash
pip install -r requirements.txt
```

- Run the app with `uvicorn` (app must expose an ASGI app object named `app`):

```bash
uvicorn app:app --reload
```

Model, inputs, and outputs

- `model.json` contains the model artifacts and metadata, including the input column names expected by the prediction code. When you replace or update the model file, verify and update the input column mapping in the code so incoming requests are mapped correctly to the model features.
- If the model's input columns change (names, order, or count), update the request parsing logic and any input validation to match the new schema.
- The `predict` function (in `app.py` or the model wrapper) defines the model output. If the model's return type or shape changes (e.g., single value -> probabilities vector -> dict of classes), update the function's return handling and the API response format accordingly so clients receive the expected JSON structure.
- After changing model files or the predict return, run the tests and exercise the endpoint to confirm the API and schema remain compatible with clients.

Files

- `app.py`: main ASGI application and endpoint handlers
- `model.json`: model data and metadata (defines input columns)
- `requirements.txt`: Python dependencies

