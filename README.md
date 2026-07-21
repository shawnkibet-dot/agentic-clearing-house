# ⚖️ The Agentic Clearing House Protocol
### An Architectural Simulation Blueprint for Verification-Native Agentic Commerce

An open-source, headless architectural simulation designed to model a **Deterministic Cleared Sandbox** protocol framework. This repository serves as a runnable specification to demonstrate a solution to the *Verification Liability Gap* in autonomous agent transactions (e.g., Stripe `x402`, Coinbase `AP2`, and Model Context Protocol pipelines).

---

## 🟥 The Core Problem
As payment rails scale for the machine economy, modern protocols focus exclusively on identity authentication and transaction value routing. However, Layer-2 blockchain transfers and agentic payment APIs execute with **instant, irreversible finality**. If a counterparty agent delivers a corrupted JSON schema, a malformed dataset, or an empty file array, the capital is permanently lost. Traditional payment pipes intentionally reject the legal and financial liability of inspecting payload contents.

## 🟩 Our Solution: Verification-Native Clearing
This protocol introduces an independent, off-chain cryptographic arbitration gate framework. Instead of settling funds blindly, the buyer agent locks capital inside a mock automated vault. The payload is ingested and processed inside an isolated container environment. Funds are unlocked only when the payload satisfies exact structural predicates.

**Note on Scope**: This repository is explicitly an **Architectural Simulation and Design Specification**, not a production-grade systems engine. It does not run native WebAssembly (WASM) runtimes or low-level Intel SGX/AWS Nitro drivers. It is a lightweight local testbed designed to demonstrate the core workflow logic (Verify → Sign → Settle) to the agent developer ecosystem in under 5 minutes without hardware setup overhead.

---

## 📦 System Architecture & Node Configuration

The protocol simulation is orchestrated inside a closed virtual network bridge using Docker Compose, isolating three distinct mock services:
1. **`buyer_agent`**: Simulates a non-human client locking mock stablecoins into escrow and executing client-side transaction triggers.
2. **`seller_agent`**: Simulates an automated asset provider packing datasets inside an `AES-GCM` encryption simulation envelope and transmitting ephemeral keys.
3. **`escrow_router`**: Models the clearing judge. It decrypts incoming arrays inside local container memory space, evaluates data structures against strict JSON schema parameters, and generates an asymmetric `Ed25519` cryptographic signature to represent a simulated hardware enclave proof.

---

## 🧪 Simulated Testing Pipeline & Architectural Workflows

When the network is initialized via Docker, the pipeline executes three sequential, automated validation scenarios to demonstrate the protocol rules:

### 🟢 1. The Happy Path (Standard Success Workflow)
* **Mechanics**: The seller delivers a valid 4-column dataset matching `schema_rules.json`.
* **Outcome**: The router validates formatting, signs an output proof hash via its local key pair, and triggers a mock ledger settlement log.

### 🟡 2. The Structure Exploit (Malicious Delivery Workflow)
* **Mechanics**: The seller attempts transaction fraud by submitting an empty file array or corrupted schema layout.
* **Outcome**: The clearing engine flags the formatting deviation, denies the cryptographic proof signature, and enforces a mock capital refund to the buyer.

### 🔴 3. The Infinite Loop Attack (Simulated DoS Protection)
* **Mechanics**: An unverified script attempts to trap the clearing host inside an endless recursion loop to drain compute resources.
* **Outcome**: The router demonstrates the concept of an execution safety boundary. The transaction logs hit a hardcoded **10,000,000 instruction limit ceiling representation**, triggering an immediate process halt (`os._exit`), dropping the connection to illustrate state preservation.

---

## 🚀 Single-Command Local Deployment

Ensure you have [Docker Desktop](https://docker.com) running in the background. Clone this directory to your machine, open your native terminal inside the root folder, and spin up the complete automated network:

```bash
docker compose up --build
```

