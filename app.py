from flask import Flask, request, jsonify, send_from_directory
import os
from medical_bot import bot

app = Flask(__name__)

# Serve the main page
@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

# Chat API endpoint
@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '')
    
    if not user_message:
        return jsonify({'error': 'No message provided'}), 400
    
    result = bot.predict(user_message)
    
    return jsonify({
        'response': result['response'],
        'condition': result['condition'],
        'confidence': result['confidence']
    })

# Serve static files
@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('.', path)

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')