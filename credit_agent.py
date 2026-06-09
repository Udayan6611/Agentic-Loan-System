from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/api/v1/credit', methods=['POST'])
def check_credit():
    data = request.json
    user_id = data['user_id']

    conn = sqlite3.connect('enterprise_bank.db')
    cursor = conn.cursor()
    cursor.execute("SELECT credit_score, active_defaults FROM credit_history WHERE user_id = ?", (user_id,))
    result = cursor.fetchone()
    
    if result:
        score, defaults = result
        if defaults == 0 and score >= 700:
            return jsonify({"agent": "CREDIT_NODE", "status": "APPROVED", "risk": "LOW"})
    
    return jsonify({"agent": "CREDIT_NODE", "status": "REJECTED", "risk": "HIGH"})

if __name__ == '__main__':
    # Credit Agent runs on port 5002
    app.run(port=5002)