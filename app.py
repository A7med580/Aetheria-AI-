from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from model_loader import get_bot_response
import os

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app) # Enable CORS for frontend integration

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '')
    mode = data.get('mode', 'sequential')
    
    if not user_message:
        return jsonify({"error": "No message provided"}), 400
    
    response = get_bot_response(user_message, mode)
    return jsonify({"response": response})

# Serve the index.html file from the root
@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

# Serve other static files (CSS, JS, images)
@app.route('/<path:path>')
def serve_static_files(path):
    if os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    return jsonify({"error": "Not Found"}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5001, threaded=False)
