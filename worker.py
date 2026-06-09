from flask import Flask, request, jsonify
import sqlite3

# This sets up the Flask API
app = Flask(__name__)

# This is the "phone number" (Endpoint) the Manager will call
@app.route('/check_kyc', methods=['POST'])
def check_kyc():
    # 1. Read the user ID sent by the Manager
    incoming_data = request.json
    customer_id = incoming_data['user_id']

    # 2. Open the Database and search for that ID
    conn = sqlite3.connect('bank.db')
    cursor = conn.cursor()
    cursor.execute("SELECT kyc_status FROM users WHERE id = ?", (customer_id,))
    result = cursor.fetchone()
    
    # 3. Send the answer back to the Manager
    if result and result[0] == 'VERIFIED':
        return jsonify({"status": "CLEARED"})
    else:
        return jsonify({"status": "REJECTED"})

# This turns the server on, running on port 5001
if __name__ == '__main__':
    app.run(port=5001)