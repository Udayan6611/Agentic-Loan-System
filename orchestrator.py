import requests

def process_complex_workflow(customer_id):
    print(f"\n[Orchestrator] Initiating Multi-Agent Workflow for User: {customer_id}")
    payload = {"user_id": customer_id}
    
    try:
        # --- PIPELINE STEP 1: KYC AGENT ---
        print("[Orchestrator] Routing to KYC Agent...")
        # We use timeouts to ensure the system doesn't hang if an agent crashes
        kyc_response = requests.post("http://127.0.0.1:5001/api/v1/kyc", json=payload, timeout=3)
        kyc_data = kyc_response.json()
        
        if kyc_data["status"] != "CLEARED":
            print("[Orchestrator] Workflow Halted: KYC Verification Failed.")
            return
            
        print("[Orchestrator] KYC Cleared. Proceeding to Step 2.")

        # --- PIPELINE STEP 2: CREDIT AGENT ---
        print("[Orchestrator] Routing to Credit Agent...")
        credit_response = requests.post("http://127.0.0.1:5002/api/v1/credit", json=payload, timeout=3)
        credit_data = credit_response.json()
        
        if credit_data["status"] == "APPROVED":
            print(f"[Orchestrator] SUCCESS! Loan Approved. Risk Level: {credit_data['risk']}")
        else:
            print(f"[Orchestrator] Workflow Halted: Credit Rejected. Risk Level: {credit_data['risk']}")
            
    except requests.exceptions.ConnectionError:
        print("[Orchestrator] CRITICAL ERROR: A worker agent is offline. Distributed network failure.")
    except requests.exceptions.Timeout:
        print("[Orchestrator] TIMEOUT: A worker agent took too long to respond.")

# Execute the workflow
process_complex_workflow(101)