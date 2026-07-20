import json
import os
from fastapi import FastAPI
import uvicorn
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "healthy"}

def package_and_seal(raw_data: dict):
    ephemeral_key = AESGCM.generate_key(bit_length=256)
    aesgcm = AESGCM(ephemeral_key)
    nonce = os.urandom(12)
    ciphertext = aesgcm.encrypt(nonce, json.dumps(raw_data).encode('utf-8'), None)
    return ciphertext.hex(), ephemeral_key.hex(), nonce.hex()

@app.get("/asset/happy_path")
def clear_happy_path_asset():
    good_dataset = {
        "columns": ["timestamp", "location", "temperature_c", "humidity_pct"],
        "data": [["2026-07-03T17:00:00Z", "Frankfurt", 19.8, 42.1]]
    }
    cipher, key, nonce = package_and_seal(good_dataset)
    return {"encrypted_data": cipher, "key": key, "nonce": nonce}

@app.get("/asset/malicious_schema")
def clear_malicious_asset():
    corrupted_dataset = {
        "columns": ["timestamp", "garbage_input"],
        "data": [["2026-07-03T17:00:00Z", "EXPLOIT_ATTEMPT"]]
    }
    cipher, key, nonce = package_and_seal(corrupted_dataset)
    return {"encrypted_data": cipher, "key": key, "nonce": nonce}

@app.get("/asset/dos_loop")
def clear_dos_asset():
    dos_attack_vector = {
        "exploit": "FORCE_RECURSION",
        "payload": "RUN_INFINITE_LOOP"
    }
    cipher, key, nonce = package_and_seal(dos_attack_vector)
    return {"encrypted_data": cipher, "key": key, "nonce": nonce}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8081, log_level="warning")
