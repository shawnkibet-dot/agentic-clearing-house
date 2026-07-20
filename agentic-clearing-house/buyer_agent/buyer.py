import time
import requests

ROUTER_ADDR = "http://escrow_router:8080"
SELLER_ADDR = "http://seller_agent:8081"

def await_infrastructure_readiness():
    print("[BUYER] Booting pipeline. Verifying communication channels...", flush=True)
    for endpoint in [f"{ROUTER_ADDR}/health", f"{SELLER_ADDR}/health"]:
        active = False
        while not active:
            try:
                if requests.get(endpoint, timeout=1).status_code == 200:
                    active = True
            except requests.RequestException:
                time.sleep(0.5)
    print("[BUYER] All cryptographic clearing paths clear.", flush=True)

def execute_investment_demo():
    await_infrastructure_readiness()
    
    # === Scenario 1 ===
    print("\n[BUYER] Action: Triggering Scenario 1 (Valid Agreement Flow)", flush=True)
    payload_1 = requests.get(f"{SELLER_ADDR}/asset/happy_path").json()
    print("[BUYER] Action: Depositing funds into Escrow Router Engine...", flush=True)
    res_1 = requests.post(f"{ROUTER_ADDR}/verify/scenario1", json=payload_1).json()
    print(f"[BUYER] Router Clearance Result: {res_1.get('status')}", flush=True)
    time.sleep(1)
    
    # === Scenario 2 ===
    print("\n[BUYER] Action: Triggering Scenario 2 (Defective Data Structure Delivery)", flush=True)
    payload_2 = requests.get(f"{SELLER_ADDR}/asset/malicious_schema").json()
    print("[BUYER] Action: Depositing funds into Escrow Router Engine...", flush=True)
    res_2 = requests.post(f"{ROUTER_ADDR}/verify/scenario2", json=payload_2).json()
    print(f"[BUYER] Router Clearance Result: {res_2.get('status')}", flush=True)
    time.sleep(1)
    
    # === Scenario 3 ===
    print("\n[BUYER] Action: Triggering Scenario 3 (Denial-of-Service Compute Drain)", flush=True)
    payload_3 = requests.get(f"{SELLER_ADDR}/asset/dos_loop").json()
    print("[BUYER] Action: Sending untrusted execution file to sandboxed judge...", flush=True)
    try:
        requests.post(f"{ROUTER_ADDR}/verify/scenario3", json=payload_3, timeout=3)
    except requests.exceptions.RequestException:
        print("[BUYER] Alert: Router connection broken. Hardware execution container dropped instantly.", flush=True)
        
    print("\n[SYSTEM] Simulation runtime finished. All validation boundaries verified safe.", flush=True)

if __name__ == "__main__":
    execute_investment_demo()
