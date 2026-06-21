# STEE: Solana AI Kit Transaction Reliability Skill

STEE (Solana Transaction Execution Engine) is a drop-in transaction reliability skill for the Solana AI Kit. It transforms transaction execution from a network-dependent gamble into a deterministic pre-flight decision problem for AI agents, ensuring agents **never send a Solana transaction blindly**.

---

## 🛠️ Callable Skill Interface (API)

AI Agents call the following tools programmatically before broadcasting any transaction:

1. **`stee.simulate(tx)`**: Performs pre-flight local simulation and parses log traces for errors.
2. **`stee.score(tx)`**: Evaluates simulation output and RPC state to calculate a failure risk score ($0.0 \➔ 1.0$).
3. **`stee.route(tx)`**: Selects the optimal execution lane based on risk scoring class.
4. **`stee.execute(tx)`**: Broadcasts the payload using the designated lane (standard RPC, fallback nodes, or Jito).
5. **`stee.repair(tx)`**: Intercepts failure signals, mutates parameters, and triggers the self-healing loop.

---

## 🧠 Progressive Loading & Context Decomposition

To minimize token usage and maximize agent context efficiency, STEE employs a **progressive loading framework** partitioned into three operational context layers:

```
[User Request]
      ↓
[Layer 1: Risk Scoring (Cheap Context)] ➔ Load: stee.simulate() & stee.score()
      ↓
[Layer 2: Optimization Lanes (Execution)] ➔ Load: stee.route() & stee.execute()
      ↓
[Layer 3: Bounded Self-Healing (Recovery)] ➔ Load: stee.repair()
```

### 🔹 Layer 1: Cheap Decision Context (Risk Scoring)
- **Objective**: Simulates the transaction and computes the risk score without executing on-chain.
- **Reference Modules**:
  - [simulation.md](file:///c:/Users/kkune/Downloads/svvv/skill/simulation.md) for simulation checks and fee estimation.

### 🔹 Layer 2: Execution Logic (Lane Routing)
- **Objective**: Maps transaction to execution lanes and schedules broadcast.
- **Reference Modules**:
  - [routing.md](file:///c:/Users/kkune/Downloads/svvv/skill/routing.md) for standard, fallback, and MEV-Jito routing.

### 🔹 Layer 3: Deep Recovery Loops (Self-Healing)
- **Objective**: Automatically diagnoses runtime failures and applies mutations.
- **Reference Module**:
  - [recovery.md](file:///c:/Users/kkune/Downloads/svvv/skill/recovery.md) for dynamic fee scaling, blockhash refreshing, and alternate RPC redirection.
