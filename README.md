# Solana AI Kit Skill: Transaction Reliability Layer (STEE)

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

## 🛠️ Callable Skill Interface (API)

### 🔌 The Agent Hook (Single Entrypoint)

For AI agents, integration is simplified to a single primary interface. Agents do not need to manage the complexity of RPCs or priority fees. They simply call:

```typescript
// The ONLY entrypoint required for AI agents
const signature = await stee.execute(transaction);
```

### Under the Hood API

STEE decomposes this call into five modular methods:
1. **`stee.simulate(tx)`**: Performs pre-flight local simulation and parses log traces for errors.
2. **`stee.score(tx)`**: Evaluates simulation outputs and RPC congestion states to calculate a failure risk score ($0.0 \➔ 1.0$).
3. **`stee.route(tx)`**: Selects the optimal execution lane based on risk scoring class.
4. **`stee.execute(tx)`**: Broadcasts the payload using the designated lane (standard RPC, fallback nodes, or Jito).
5. **`stee.repair(tx)`**: Intercepts failure signals, mutates parameters, and triggers the self-healing loop.

---

## ⚙️ Stateful Execution Model (Mutation Flow)

When an agent triggers execution, the transaction progresses through a stateful mutation pipeline:

```
[Agent triggers stee.execute(tx0)]
              ↓
    [stee.simulate(tx0)] ─── (Success) ───➔ [Broadcast directly via Fast Lane]
              ↓
           (Fail)
              ↓
  [Mutate Transaction: tx1]
  - Refresh recentBlockhash
  - Scale Compute Units (+20% padding)
  - Escalate priority fee (1.5x multiplier)
              ↓
    [stee.simulate(tx1)] ─── (Fail) ──────➔ [ABORT: Prevent burning fees]
              ↓
          (Success)
              ↓
    [Broadcast mutated tx1] ──────────────➔ [Confirm signature & return]
```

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

This runs a local simulation which:
1. Simulates a swap under high congestion.
2. Calculates the risk score and routes it to the Jito/Self-Healing lanes.
3. Automatically repairs the compute budget limit (+20%) and fee multipliers (1.5x) inside the recovery loop.
4. Enforces the **Re-Simulation Hard Gate** before finalizing execution.

---

## 📄 License
This project is licensed under the [MIT License](file:///c:/Users/kkune/Downloads/svvv/LICENSE) - see the LICENSE file for details.
