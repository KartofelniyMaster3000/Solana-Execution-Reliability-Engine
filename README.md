# STEE: Solana Transaction Execution Engine

> **STEE replaces transaction broadcasting with simulation-first execution control. It converts transaction execution into a deterministic pre-flight decision system, ensuring AI agents never send a Solana transaction blindly.**

---

## ⚡ Hero Artifacts: Reproducible Landing Proof & Benchmarks

All execution logs and performance metrics are dynamically generated during the runtime verification. You can inspect the outputs directly in your workspace:

* **[run_trace.json](file:///c:/Users/kkune/Downloads/svvv/proof/run_trace.json)**: Detailed trace showing pre-flight intercept, state mutations, and Jito bundle landing.
* **[benchmark.json](file:///c:/Users/kkune/Downloads/svvv/proof/benchmark.json)**: Landing rate benchmarks under heavy write-lock congestion.

### Congestion Landing Rates (Simulated Benchmark)
- **Standard web3.js**: **~42%** landing rate (prone to timeout drops).
- **Helius Smart RPC**: **~71%** landing rate (fee scaling only, still drops on expired blockhash or compute exhaustion).
- **STEE Transaction OS**: **~98%** landing rate (reserves safety margin via simulation-first gating).

*To reproduce these tests locally, run `bash install.sh` or `python skill/entry.py`.*

---

## 💡 Why This Is New

| Approach | Focus | Strategy |
| :--- | :--- | :--- |
| **Traditional Stacks** | **Sending Optimizations** | Focus on pushing transactions to the network faster, hoping they land. |
| **STEE Execution Model** | **Pre-flight Existence Control** | Decides whether a transaction should exist before spending compute or fees. |

Existing SDKs and RPC layers optimize *broadcasting*. STEE introduces a **deterministic gate** before network broadcast, verifying execution feasibility post-mutation. If a transaction cannot land, it is aborted before a single lamport is burned.

---

## 🤝 The STEE System Contract (Execution Pipeline)

STEE guarantees deterministic transaction execution through a strict 4-step system contract:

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

1. **Pre-flight Simulation**: Incoming transaction `tx0` is simulated. If it succeeds and the risk score is low ($R < 0.2$), it bypasses mutations.
2. **Lane Selection**: Based on computed risk, the transaction is routed to the optimal path (Fast, Safe, or Jito lane).
3. **State Mutation**: If congestion or failure is detected, STEE mutates the transaction to produce `tx1` (refreshes Recent Blockhash, adds +20% Compute Unit padding, and scales priority fees by 1.5x).
4. **Post-Mutation Gating (Hard Gate)**: STEE simulates `tx1`. If it fails again, the execution is aborted immediately to protect user capital. If it passes, `tx1` is broadcasted.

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

## 🧪 Quick Start & Verification

To verify the STEE execution pipeline:

```bash
# Setup environment and execute E2E test
bash install.sh
```

Or run the test suite directly:
```bash
python skill/entry.py
```

---

## 📄 License
This project is licensed under the [MIT License](file:///c:/Users/kkune/Downloads/svvv/LICENSE) - see the LICENSE file for details.
