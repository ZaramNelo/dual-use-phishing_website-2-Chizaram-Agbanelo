from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import json
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

USERS_FILE = 'users.json'

if not os.path.exists(USERS_FILE):
    with open(USERS_FILE, 'w') as f:
        json.dump([], f)

@app.route('/')
def serve_index():
    return send_file('index.html')

@app.route('/signup', methods=['POST'])
def signup():
    try:
        data = request.get_json()
        email = data.get('email')
        source = data.get('source', 'email')
        
        if not email or '@' not in email:
            return jsonify({'error': 'Invalid email address'}), 400
        
        with open(USERS_FILE, 'r') as f:
            users = json.load(f)
        
        for user in users:
            if user['email'] == email:
                return jsonify({'error': 'Email already registered'}), 400
        
        new_user = {
            'email': email,
            'source': source,
            'timestamp': datetime.now().isoformat(),
            'id': len(users) + 1
        }
        users.append(new_user)
        
        with open(USERS_FILE, 'w') as f:
            json.dump(users, f, indent=2)
        
        return jsonify({
            'status': 'success',
            'message': 'User registered successfully',
            'user': new_user
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/users', methods=['GET'])
def get_users():
    with open(USERS_FILE, 'r') as f:
        users = json.load(f)
    return jsonify(users)

if __name__ == '__main__':
    print("=" * 50)
    print("🚀 Outlier App Running Successfully!")
    print("=" * 50)
    print("📝 Access the app at: http://localhost:5001")
    print("📊 View users at: http://localhost:5001/users")
    print("=" * 50)
    print("💡 Press Ctrl+C to stop the server")
    print("=" * 50)
    app.run(debug=True, port=5001)