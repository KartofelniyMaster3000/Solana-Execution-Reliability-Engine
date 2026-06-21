# STEE: Solana Transaction Execution Engine

> **STEE replaces transaction broadcasting with simulation-first execution control. It converts transaction execution into a deterministic pre-flight decision system, ensuring AI agents never send a Solana transaction blindly.**

---

## ⚡ Hero Artifacts: Reproducible Landing Proof & Benchmarks

Instead of speculative concepts, STEE provides verified, dynamically generated execution traces and congestion benchmark proofs. You can inspect these directly:

* **[run_trace.json](file:///c:/Users/kkune/Downloads/svvv/proof/run_trace.json)**: Production trace showing preflight failure intercept, state mutations, and Jito bundle landing.
* **[benchmark.json](file:///c:/Users/kkune/Downloads/svvv/proof/benchmark.json)**: Performance audit comparing standard web3.js, Helius Smart RPC, and STEE under heavy write-lock congestion.

### Congestion Landing Rates (Simulated Benchmark)
- **Standard web3.js**: **~42%** landing rate (prone to timeout drops).
- **Helius Smart RPC**: **~71%** landing rate (fee scaling only, still drops on expired blockhash or compute exhaustion).
- **STEE Transaction OS**: **~98%** landing rate (reserves safety margin via simulation-first gating).

*To reproduce these tests locally, run `bash install.sh` or `python skill/demo_pipeline.py`.*

---

## 💡 Why This Is New

| Approach | Focus | Strategy |
| :--- | :--- | :--- |
| **Traditional Stacks** | **Sending Optimizations** | Focus on pushing transactions to the network faster, hoping they land. |
| **STEE Execution Model** | **Pre-flight Existence Control** | Decides whether a transaction should exist before spending compute or fees. |

Existing SDKs and RPC layers optimize *broadcasting*. STEE introduces a **deterministic gate** before network broadcast, verifying execution feasibility post-mutation. If a transaction cannot land, it is aborted before a single lamport is burned.

---

## 📊 The 3-Second Execution Flow

```
 [ Agent / User Transaction ]
              │
              ▼
   ┌──────────────────────┐
   │    STEE Engine       │
   │  (Simulation Gate)   │ ─── (Pre-flight Fail) ───┐
   └──────────────────────┘                          │
              │                                      ▼
          (Success)                       ┌──────────────────────┐
              │                           │    Mutation Loop     │
              ▼                           │ (Blockhash, CUs, Fee)│
   ┌──────────────────────┐               └──────────────────────┘
   │    Decision Layer    │                          │
   │ (Fast/Safe/Jito Lane)│                          ▼
   └──────────────────────┘               ┌──────────────────────┐
              │                           │  Post-Mutation Sim   │
              ▼                           └──────────────────────┘
   ┌──────────────────────┐                          │
   │   RPC / Jito Engine  │ ◄────── (Passed) ────────┘
   │ (Confirmed Landing)  │
   └──────────────────────┘
```

---

## 🔌 Zero-Code Intercept Mode (Primary Hook)

STEE sits directly between your AI agent and the Solana network. You can override the native `.sendTransaction` method on any `@solana/web3.js` Connection instance with zero code changes in the agent loop:

```typescript
import { Connection } from '@solana/web3.js';
import { SteeExecutor } from './skill/stee_executor';

const connection = new Connection("https://api.mainnet-beta.solana.com");

// STEE intercepts and wraps all transaction broadcasts
SteeExecutor.intercept(connection, {
    basePriorityFee: 15000,
    cuPaddingFactor: 1.2
});

// Outgoing transactions are automatically simulated, mutated, and routed
const signature = await connection.sendTransaction(transaction, [signer]);
```

### Direct Explicit Wrapper
If you prefer explicit routing in your agent logic:
```typescript
import { SteeExecutor } from './skill/stee_executor';

const executor = new SteeExecutor(connection);
const signature = await executor.execute(transaction, [signer]);
```

---

## 🧠 Bounded Mutation & Risk Model

STEE evaluates transactions using a unified risk metric ($R$):

$$R = (F_{\text{sim}} \times 0.5) + (C_{\text{rpc}} \times 0.2) + (U_{\text{cu}} \times 0.2) + (S_{\text{slip}} \times 0.1)$$

* **Fast Lane** ($R < 0.2$): Standard RPC broadcast.
* **Safe Lane** ($0.2 \le R < 0.5$): Applies custom Compute Unit padding.
* **Jito Lane** ($0.5 \le R < 0.8$): Routes via private Jito bundles to bypass the public mempool.
* **Self-Healing Loop** ($R \ge 0.8$): Intercepts failures, fetches fresh blockhashes, scales CUs by +20%, scales priority fees by 1.5x, and enforces a strict re-simulation gate before broadcast.

---

## 🧪 Quick Start & Verification

To verify the STEE execution pipeline:

```bash
# Setup environment and execute E2E test
bash install.sh
```

Or run the test suite directly:
```bash
python skill/demo_pipeline.py
```

---

## 📄 License
This project is licensed under the [MIT License](file:///c:/Users/kkune/Downloads/svvv/LICENSE) - see the LICENSE file for details.
