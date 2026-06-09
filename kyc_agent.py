from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/api/v1/kyc', methods=['POST'])
def check_kyc():
    data = request.json
    user_id = data['user_id']

    conn = sqlite3.connect('enterprise_bank.db')
    cursor = conn.cursor()
    cursor.execute("SELECT kyc_status FROM users WHERE user_id = ?", (user_id,))
    result = cursor.fetchone()
    
    if result and result[0] == 'VERIFIED':
        return jsonify({"agent": "KYC_NODE", "status": "CLEARED"})
    return jsonify({"agent": "KYC_NODE", "status": "REJECTED"})

if __name__ == '__main__':
    # KYC Agent runs on port 5001
    app.run(port=5001)