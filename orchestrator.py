import requests

def process_loan(customer_id):
    print(f"Manager: Starting loan application for Customer ID: {customer_id}")
    
    # 1. Package the customer ID to send over the network
    payload = {"user_id": customer_id}
    
    # 2. Call the Worker Agent (This is API Integration!)
    print("Manager: Calling the KYC Agent over the network...")
    
    try:
        # We send a POST request to the Flask server we started in Step 3
        response = requests.post("http://127.0.0.1:5001/check_kyc", json=payload)
        answer = response.json()
        
        # 3. Make a decision based on the Worker's answer
        if answer["status"] == "CLEARED":
            print("Manager: KYC is verified! Loan Approved.")
        else:
            print("Manager: KYC failed. Loan Rejected.")
            
    except requests.exceptions.ConnectionError:
        print("Manager: ERROR! The Worker Agent is asleep (server is offline).")

# Let's test it with the fake user we made (ID: 101)
process_loan(101)