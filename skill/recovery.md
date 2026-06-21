# STEE: Bounded Self-Healing & Recovery Loops

When a transaction fails or drops due to congestion, STEE triggers the self-healing loop.

---

## ⚙️ Bounded Recovery Policy

If an execution timeout or failure occurs, STEE applies the following mutations:
1. **Fresh Blockhash**: Re-fetches the latest blockhash to prevent expiry.
2. **CU Padding**: Increases the Compute Unit limit by +20% to prevent Out-of-Gas errors.
3. **Fee Escalation**: Multiplies priority fee by 1.5x.
4. **RPC Redirection**: Rotates connection pool to a secondary/fallback RPC endpoint.

---

## 🚨 Critical Execution Gate

A mutated transaction is **ONLY** broadcast if it passes the post-mutation simulation:
- **`post_mutation_simulation.success == true`**

If simulation fails again after mutations, execution is halted to prevent burning priority fees on failing transactions.
