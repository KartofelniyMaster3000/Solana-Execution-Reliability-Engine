# STEE Transaction OS (Solana Transaction Execution Engine)

> **STEE turns Solana transaction execution from a network-dependent gamble into a deterministic pre-flight decision system for AI agents.**
> 
> **STEE ensures AI agents never send a Solana transaction blindly.**

---

## 🏁 10-Second Pitch (Why This Wins)

### Without STEE (Reactive Failure)
- AI agents send transactions blindly with static/guessed priority fees.
- RPC congestion causes dropped signatures; slot expiration triggers silent transaction expiry.
- The agent loop breaks, requiring manual intervention or resulting in infinite retry loops.

### With STEE (Autonomous Control)
- STEE intercepts transaction payloads at the decision layer before broadcast.
- Simulates execution, evaluates failures, and selects the optimal path (Fast / Safe / Jito / Self-Healing).
- Automatically repairs and re-submits dropped payloads via bounded recovery loops.

---

## 🏆 Why Existing Solana Stacks Fail (STEE Dominance)

| Stack / Tool | How it behaves under high congestion ($>80\%$) | Why it fails |
| :--- | :--- | :--- |
| **Standard web3.js** | Sends transaction directly to standard RPC nodes. | **Blind Retries**: No pre-flight validation or adaptive fees. High rate of drops. |
| **Helius Smart RPC** | Prioritizes fees dynamically but sends directly. | **No Decision Layer**: Lacks intelligence to rotate RPCs or mutate compute limits on instruction failure. |
| **Jupiter Routing** | Finds the best routes/quotes on-chain. | **Routing Only**: Does not recover or heal transactions when the network drops them. |
| **Jito Naive Usage** | Packages transactions as private bundles. | **MEV Protection Only**: Doesn't auto-re-sign or adjust parameters if bundles fail to land. |
| **STEE Engine** | **Probabilistic Decision Layer + Bounded Self-Healing** | **Always Lands**: Pre-flight simulation gating, dynamic lane selection, auto-mutation, and post-mutation validation. |

---

## 📊 The 3-Second Execution Flow Graph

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

## 🔌 The Intercept Mode & Agent Hook (Primary Interfaces)

STEE sits directly between your AI agent and the Solana RPC network. It can be integrated either as a drop-in middleware interceptor or as a direct execution wrapper.

### 1. Intercept Mode (Zero Code-Change Integration)
You can inject STEE directly into any existing Solana `@solana/web3.js` connection object. This overrides the native `.sendTransaction` call so that all agent actions automatically use the STEE self-healing pipeline:

```typescript
import { Connection } from '@solana/web3.js';
import { SteeExecutor } from './skill/stee_executor';

const connection = new Connection("https://api.mainnet-beta.solana.com");

// STEE literally sits between your agent and the RPC
SteeExecutor.intercept(connection, {
    basePriorityFee: 15000,
    cuPaddingFactor: 1.2
});

// Any standard agent transaction now goes through STEE decision gating automatically!
const signature = await connection.sendTransaction(transaction, [signer]);
```

### 2. Direct Executor Wrapper
Alternatively, agents can route transactions directly via the executor wrapper:

```typescript
import { SteeExecutor } from './skill/stee_executor';

const executor = new SteeExecutor(connection);

// The ONLY entrypoint required for explicit agent routing
const signature = await executor.execute(transaction, [signer]);
```

---

## ⚙️ Stateful Execution Model (Mutation Flow)

When an execution is initiated, the transaction state undergoes physical parameter mutations to adapt to network loads:
1. **Simulation Gate**: Run pre-flight `simulateTransaction` check. If successful, land immediately.
2. **Failure Mutation**: If dropped or rejected:
   * **Re-sign & Refresh**: Fetches a fresh recentBlockhash to prevent expiry.
   * **Compute Budget Modification**: Prepends a `setComputeUnitLimit` instruction with a `cuPaddingFactor` (+20%).
   * **Priority Fee Escalation**: Prepends a `setComputeUnitPrice` instruction scaling priority fees by 1.5x.
3. **Hard Gate Verification**: Run simulation on the mutated payload. If it fails, abort immediately to prevent fee wastage.

---

## 📂 Live Run Proof

You can review a full, detailed JSON execution trace log containing simulation failures, applied state mutations, and final bundle execution landing in:
* [real_run_trace.json](file:///c:/Users/kkune/Downloads/svvv/skill/real_run_trace.json)

---

## 🧠 Risk Scoring Model

The **Risk Score ($R$)** is calculated using:

$$R = (F_{\text{sim}} \times 0.5) + (C_{\text{rpc}} \times 0.2) + (U_{\text{cu}} \times 0.2) + (S_{\text{slip}} \times 0.1)$$

- **Simulation Failure ($F_{\text{sim}}$)**: Pre-flight simulation check (1 if failed, 0 if succeeded).
- **RPC Congestion ($C_{\text{rpc}}$)**: Saturation level of write-locked accounts ($0.0 \➔ 1.0$).
- **CU Utilization ($U_{\text{cu}}$)**: Compute unit pressure ratio ($0.0 \➔ 1.0$).
- **Slippage Volatility ($S_{\text{slip}}$)**: DeFi slippage threshold risk ($0.0 \➔ 1.0$).

---

## 🧪 Quick Start & Interactive Demo

To initialize the skill and verify the entire end-to-end self-healing execution:

```bash
# Install and run validation checks
bash install.sh
```

Or run the pipeline driver directly:
```bash
python skill/demo_pipeline.py
```

---

## 📄 License
This project is licensed under the [MIT License](file:///c:/Users/kkune/Downloads/svvv/LICENSE) - see the LICENSE file for details.
