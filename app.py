from flask import Flask, request, render_template, jsonify
import joblib
import numpy as np
import os

app = Flask(__name__)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    

FEATURES =['PM2.5', 'PM10', 'NO', 'NO2', 'NOx', 'NH3', 'CO', 'SO2', 'O3', 'Benzene', 'Toluene', 'Xylene', 'AQI_prev']


# -------------------------------------------------------------------

# ----- Model file names -----
MODEL_FILES = {
    "Linear Regression": "lr_model.pkl",
    "Decision Tree": "dt_model.pkl",
    "Random Forest": "rf_model.pkl"
}


# ----- Load models safely -----
models = {}
for name, fname in MODEL_FILES.items():
    path = os.path.join(os.path.dirname(os.path.abspath(_file_)), fname)
    if os.path.exists(path):
        try:
            models[name] = joblib.load(path)
            app.logger.info(f"{name} model loaded successfully from {path}")
        except Exception as e:                                                                                                                                                                                                                             
            models[name] = None
            app.logger.warning(f"Error loading {name} from {path}: {e}")
    else:
        models[name] = None
        app.logger.warning(f"Model file not found: {path}")

# ----- Home route -----
@app.route("/", methods=["GET"])
def home():
    model_names = [k for k, v in models.items() if v is not None]
    return render_template("index.html", features=FEATURES, models=model_names)

# ----- Predict route (form submission) -----
@app.route("/predict", methods=["POST"])
def predict():
    model_name = request.form.get("model")
    selected_model = models.get(model_name)

    values = []
    errors = []

    for feat in FEATURES:
        raw = request.form.get(feat)
        if raw is None or raw.strip() == "":
            errors.append(f"Missing value for {feat}")
            values.append(0)
        else:
            try:
                values.append(float(raw))
            except ValueError:
                errors.append(f"Invalid number for {feat}: {raw}")
                values.append(0)

    X = np.array(values).reshape(1, -1)

    prediction = None
    comparison = {}

    if selected_model is not None:
        try:
            prediction = float(selected_model.predict(X)[0])
        except Exception as e:
            errors.append(f"Prediction error: {e}")
    else:
        for name, mdl in models.items():
            if mdl is None:
                comparison[name] = "Model file missing"
            else:
                try:
                    comparison[name] = float(mdl.predict(X)[0])
                except Exception as e:
                    comparison[name] = f"Prediction error: {e}"

    return render_template(
        "index.html",
        features=FEATURES,
        models=[k for k, v in models.items() if v is not None],
        prediction=prediction,
        comparison=comparison,
        errors=errors
    )

# ----- API predict route -----
@app.route("/api/predict", methods=["POST"])
def api_predict():
    data = request.get_json()
    features_list = data.get("features")
    model_name = data.get("model")

    if not isinstance(features_list, list):
        return jsonify({"error": "features must be a list"}), 400
    if len(features_list) != len(FEATURES):
        return jsonify({"error": f"features length must be {len(FEATURES)}"}), 400

    model = models.get(model_name)
    if model is None:
        return jsonify({"error": f"model {model_name} not available"}), 400

    X = np.array(features_list).reshape(1, -1)
    try:
        pred = float(model.predict(X)[0])
        return jsonify({"prediction": pred, "model": model_name})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ----- Run app -----
if _name_ == "_main_":
    app.run(debug=True)