import subprocess
import time
import sys

def simulate_distributed_network():
    print("--- [System] Initializing Enterprise Database ---")
    subprocess.run([sys.executable, "database.py"])

    print("--- [System] Booting up Worker Agents... ---")
    # Popen runs these in the background so the script can keep moving
    kyc_process = subprocess.Popen([sys.executable, "kyc_agent.py"])
    credit_process = subprocess.Popen([sys.executable, "credit_agent.py"])

    # Give the Flask servers 3 seconds to fully start and bind to their ports
    time.sleep(3)
    
    print("\n--- [System] Servers Online. Starting Master Orchestrator ---\n")
    try:
        # Run the orchestrator workflow
        subprocess.run([sys.executable, "orchestrator.py"])
    finally:
        # Clean up: Kill the background servers when the orchestrator finishes
        print("\n--- [System] Shutting down Worker Agents ---")
        kyc_process.terminate()
        credit_process.terminate()
        print("--- [System] Network Offline ---")

if __name__ == "__main__":
    simulate_distributed_network()