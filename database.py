import sqlite3

# 1. Connect to the database
conn = sqlite3.connect('enterprise_bank.db')
cursor = conn.cursor()

# 2. Table 1: Simulated KYC Data
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY,
        kyc_status TEXT
    )
''')

# 3. Table 2: Simulated Credit History
cursor.execute('''
    CREATE TABLE IF NOT EXISTS credit_history (
        user_id INTEGER PRIMARY KEY,
        credit_score INTEGER,
        active_defaults INTEGER
    )
''')

# 4. Seed the database with a test user
cursor.execute("INSERT OR IGNORE INTO users (user_id, kyc_status) VALUES (101, 'VERIFIED')")
cursor.execute("INSERT OR IGNORE INTO credit_history (user_id, credit_score, active_defaults) VALUES (101, 750, 0)")

conn.commit()
conn.close()

print("Database upgraded: KYC and Credit tables created successfully.")