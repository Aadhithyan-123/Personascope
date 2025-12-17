from flask import Flask, request, jsonify
from flask_cors import CORS
import logging
import text_analysis, im, personaliity_coach, job, ai_twin1
app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

@app.route('/')
def home():
    return jsonify({"message": "🚀 NeuroVerge-X API is Running on Port 10000!"})

# 🔹 Text Analysis Endpoint
@app.route('/analyze_text', methods=['POST'])
def analyze_text():
    try:
        data = request.json
        if not data or "text" not in data:
            return jsonify({"error": "Invalid input, 'text' field required"}), 400
        
        result = text_analysis.analyze(data["text"])
        return jsonify({"success": True, "result": result})
    
    except Exception as e:
        logging.error(f"Text Analysis Error: {str(e)}")
        return jsonify({"error": "Failed to analyze text"}), 500

# 🔹 Image Analysis Endpoint
@app.route('/analyze_image', methods=['POST'])
def analyze_image():
    try:
        if 'image' not in request.files:
            return jsonify({"error": "No image uploaded"}), 400
        
        file = request.files["image"]
        result = im.analyze(file)
        return jsonify({"success": True, "result": result})

    except Exception as e:
        logging.error(f"Image Analysis Error: {str(e)}")
        return jsonify({"error": "Failed to analyze image"}), 500

# 🔹 Voice Analysis Endpoint
@app.route('/analyze_voice', methods=['POST'])
def analyze_voice():
    try:
        if 'audio' not in request.files:
            return jsonify({"error": "No audio uploaded"}), 400
        
        file = request.files["audio"]
        result = personaliity_coach.analyze_voice(file)
        return jsonify({"success": True, "result": result})

    except Exception as e:
        logging.error(f"Voice Analysis Error: {str(e)}")
        return jsonify({"error": "Failed to analyze voice"}), 500

# 🔹 Job Prediction Endpoint
@app.route('/predict_job', methods=['POST'])
def predict_job():
    try:
        data = request.json
        if not data or "skills" not in data:
            return jsonify({"error": "Invalid input, 'skills' field required"}), 400
        
        result = job.predict(data["skills"])
        return jsonify({"success": True, "result": result})

    except Exception as e:
        logging.error(f"Job Prediction Error: {str(e)}")
        return jsonify({"error": "Failed to predict job"}), 500

# 🔹 AI Twin Chat Endpoint
@app.route('/ai_twin', methods=['POST'])
def ai_twin_chat():
    try:
        data = request.json
        if not data or "message" not in data:
            return jsonify({"error": "Invalid input, 'message' field required"}), 400
        
        result = ai_twin1.respond(data["message"])
        return jsonify({"success": True, "result": result})

    except Exception as e:
        logging.error(f"AI Twin Chat Error: {str(e)}")
        return jsonify({"error": "Failed to process AI Twin chat"}), 500

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=10000, debug=True)