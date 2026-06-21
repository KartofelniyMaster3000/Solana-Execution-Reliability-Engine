# STEE Decision Router Brain (SKILL.md)

This module acts as the progressive cognitive loading routing layer for the Solana Transaction Execution Engine (STEE). It defines the state transitions and decision logic for broadcasting Solana transactions safely.

---

## 🧠 Decision Router Logic

When a transaction execution request is received, the agent evaluates the execution environment through three progressive layers:

```
                [Incoming Transaction tx0]
                           │
                           ▼
          ┌──────────────────────────────────┐
          │  Layer 1: preflight_simulate()   │ ➔ Cheap checks
          └──────────────────────────────────┘
            /                              \
     (Success, Risk < 0.2)            (Fail or Risk >= 0.2)
          /                                  \
         ▼                                    ▼
  ┌──────────────┐                  ┌──────────────────────────────────┐
  │  Fast Lane   │                  │   Layer 2: lane_route(tx0)       │ ➔ Execution Lane
  │ (Direct RPC) │                  └──────────────────────────────────┘
  └──────────────┘                    /              │               \
                                     /               │                \
                                    ▼                ▼                 ▼
                             ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
                             │  Safe Lane   │ │  Jito Lane   │ │ Self-Healing │
                             │ (Fee scaled) │ │ (MEV Bundle) │ │ (Mutate tx1) │
                             └──────────────┘ └──────────────┘ └──────────────┘
                                                                       │
                                                                       ▼
                                                    ┌──────────────────────────────────┐
                                                    │ Layer 3: post_mutation_gate(tx1) │ ➔ Hard Gate
                                                    └──────────────────────────────────┘
                                                      /                              \
                                                 (Passed)                         (Failed)
                                                    /                                  \
                                                   ▼                                    ▼
                                            ┌──────────────┐                    ┌──────────────┐
                                            │ Broadcast tx1│                    │ Abort / Halt │
                                            └──────────────┘                    └──────────────┘
```

---

## 🛠️ Unified System Contract (API)

Agents interact with the execution layer via a single deterministic interface hook:

```typescript
// The primary agent entrypoint
const signature = await stee.execute(transaction);
```

### Cognitive Loading Decoupled Sub-Methods

To preserve context window size, agents progressively query sub-modules for detailed actions:

1. **`stee.simulate(tx)`**: Executes pre-flight local simulation check.
   * *Reference*: [simulation.md](file:///c:/Users/kkune/Downloads/svvv/skill/simulation.md)
2. **`stee.score(tx)`**: Evaluates simulation output and congested locks to calculate $R \in [0.0, 1.0]$.
   * *Reference*: [simulation.md](file:///c:/Users/kkune/Downloads/svvv/skill/simulation.md)
3. **`stee.route(tx)`**: Directs the payload to Fast, Safe, or Jito lanes.
   * *Reference*: [routing.md](file:///c:/Users/kkune/Downloads/svvv/skill/routing.md)
4. **`stee.repair(tx)`**: Applies CUs padding, re-signing, and prioritizes fee multipliers.
   * *Reference*: [recovery.md](file:///c:/Users/kkune/Downloads/svvv/skill/recovery.md)
