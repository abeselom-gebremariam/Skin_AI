"""Flask REST API for Skin AI image validation and lesion classification."""

import io
import logging
import os

import cv2
import numpy as np
import tensorflow as tf
from flask import Flask, jsonify, request
from flask_cors import CORS
from PIL import Image

if __package__:
    from .skin_validation import classify_skin_pattern
else:
    from skin_validation import classify_skin_pattern

# Set up logging
logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO").upper(),
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Load model with error handling
try:
    logger.info("Loading TensorFlow model...")
    model = tf.keras.models.load_model(
        "./models/skin_lesion_model_final.keras",
        compile=False,
    )
    logger.info("Model loaded successfully!")
except Exception:
    logger.critical(
        "Failed to load TensorFlow model. Classification is unavailable.",
        exc_info=True,
    )
    model = None

class_names = ["akiec", "bcc", "bkl", "df", "mel", "nv", "vasc"]


@app.route("/")
def home():
    """Return a message confirming that the backend is running."""
    return jsonify({"message": "Skin AI Backend is running!"})


@app.route("/health", methods=["GET"])
def health_check():
    """Report whether the trained classification model is available.

    Returns:
        A JSON response containing the model status and availability message.
    """
    return jsonify(
        {
            "status": "healthy" if model else "error",
            "message": "Model loaded successfully" if model else "Model failed to load",
        }
    )


@app.route("/predict", methods=["POST"])
def predict():
    """Process an uploaded image and return classification results.

    Validates the uploaded image, resizes it to 224 by 224 pixels,
    and normalizes its pixel values before model inference.

    Returns:
        A JSON response containing the predicted class, confidence score,
        and all prediction scores, or an error response.

    Note:
        Predictions are intended for educational purposes and do not
        constitute a medical diagnosis.
    """
    if model is None:
        return jsonify({"error": "Model not loaded"}), 500

    if "file" not in request.files:
        logger.warning("Prediction rejected: no file uploaded")
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    if file.filename == "":
        logger.warning("Prediction rejected: no file selected")
        return jsonify({"error": "No file selected"}), 400

    try:
        # Preprocess image
        image = Image.open(io.BytesIO(file.read())).convert("RGB")
        logger.debug("Decoded image dimensions: %s", image.size)

        # Enhanced human skin validation
        skin_check = validate_human_skin(image)
        if not skin_check["is_human_skin"]:
            return jsonify(
                {
                    "error": "Please upload human skin images only",
                    "detected_content": skin_check["detected_content"],
                    "suggestion": skin_check["suggestion"],
                    "confidence": skin_check["skin_confidence"],
                }
            ), 400

        image = image.resize((224, 224))
        image_array = np.array(image) / 255.0
        image_array = np.expand_dims(image_array, axis=0)

        # Predict
        predictions = model.predict(image_array, verbose=0)
        predicted_class = np.argmax(predictions[0])
        confidence = float(np.max(predictions[0]))

        return jsonify(
            {
                "prediction": class_names[predicted_class],
                "confidence": confidence,
                "all_predictions": predictions[0].tolist(),
            }
        )

    except Exception as e:
        logger.exception("Prediction processing failed")
        return jsonify({"error": str(e)}), 500


def validate_human_skin(image):
    """Evaluate an image using color, texture, and edge-based heuristics.

    Calculates skin-like color ratios in RGB and HSV color spaces,
    texture variance using the Laplacian operator, and edge density
    using Canny edge detection.

    Args:
        image: A PIL image converted to RGB format.

    Returns:
        dict: A dictionary containing the validation decision,
            skin confidence score, detected content, suggested action,
            edge density, and texture variance.

    Note:
        This heuristic validation does not reliably establish whether
        an image contains human skin and is not clinically validated.
    """
    img_array = np.array(image)
    height, width = img_array.shape[:2]

    # Multiple skin detection methods
    skin_confidence = 0

    # Method 1: Skin color detection in RGB
    lower_skin_rgb = np.array([0, 20, 70], dtype=np.uint8)
    upper_skin_rgb = np.array([255, 200, 255], dtype=np.uint8)
    skin_mask_rgb = cv2.inRange(img_array, lower_skin_rgb, upper_skin_rgb)
    skin_ratio_rgb = np.sum(skin_mask_rgb > 0) / (height * width)

    # Method 2: Skin color detection in HSV (better for skin)
    img_hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
    lower_skin_hsv = np.array([0, 20, 70], dtype=np.uint8)
    upper_skin_hsv = np.array([25, 255, 255], dtype=np.uint8)
    skin_mask_hsv = cv2.inRange(img_hsv, lower_skin_hsv, upper_skin_hsv)
    skin_ratio_hsv = np.sum(skin_mask_hsv > 0) / (height * width)

    # Method 3: Texture analysis
    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()

    # Method 4: Edge density (skin has fewer edges than objects/animals)
    edges = cv2.Canny(gray, 100, 200)
    edge_density = np.sum(edges > 0) / (height * width)

    # Combine confidence scores
    skin_confidence = (skin_ratio_rgb + skin_ratio_hsv) / 2

    # Decision logic
    category = classify_skin_pattern(
        skin_confidence,
        edge_density,
        laplacian_var,
    )

    is_human_skin = False
    detected_content = "unknown"
    suggestion = "Please upload a clear image of human skin"

    if category == "skin":
        is_human_skin = True
        detected_content = "Human skin detected"
        suggestion = "Proceeding with analysis..."

    elif category == "animal_pattern":
        detected_content = "Animal detected (fur/feathers pattern)"
        suggestion = "This app is for human skin analysis only"

    elif category == "object_pattern":
        detected_content = "Object or text detected"
        suggestion = "Please upload human skin images only"

    elif category == "no_skin_tones":
        detected_content = "No significant skin tones detected"
        suggestion = "Ensure the image contains visible human skin"

    elif category == "limited_skin":
        detected_content = "Limited skin area detected"
        suggestion = "Please upload a clearer image with more visible skin"

    else:
        detected_content = "Unclear content - may not be human skin"
        suggestion = "Upload a clear image of skin lesion on human skin"

    return {
        "is_human_skin": is_human_skin,
        "skin_confidence": round(skin_confidence, 3),
        "detected_content": detected_content,
        "suggestion": suggestion,
        "edge_density": round(edge_density, 3),
        "texture_variance": round(laplacian_var, 1),
    }


if __name__ == "__main__":
    app.run(debug=True, port=5000, host="0.0.0.0")
