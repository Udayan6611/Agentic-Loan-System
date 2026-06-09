import sqlite3

# 1. This creates a file called bank.db on your computer
conn = sqlite3.connect('bank.db')
cursor = conn.cursor()

# 2. This creates a table (like an Excel sheet) for users
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT,
        kyc_status TEXT
    )
''')

# 3. This inserts one fake user named Udayan into the database
cursor.execute("INSERT OR IGNORE INTO users (id, name, kyc_status) VALUES (101, 'Udayan', 'VERIFIED')")

# Save and close the database
conn.commit()
conn.close()

print("Filing cabinet (Database) created successfully!")