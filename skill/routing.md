# STEE: Optimization Lanes & Routing

Based on the calculated Risk Score, the transaction is routed through the most appropriate execution lane to optimize landing probability and cost.

---

## 🛣️ Lane Thresholds

| Risk Score Range | Designated Lane | Description |
| :--- | :--- | :--- |
| **$0.0 \➔ 0.2$** | **Fast Lane** | Standard RPC broadcast. Low cost, fast landing under normal conditions. |
| **$0.2 \➔ 0.5$** | **Safe Lane** | Optimizes Compute Units (CU) and applies priority fee multipliers. |
| **$0.5 \➔ 0.8$** | **Jito Lane** | Private MEV-protected bundle routing to bypass the public mempool. |
| **$0.8 \➔ 1.0$** | **Self-Healing Lane** | Stale recent blockhash replacement, RPC redirection, and fee scaling. |
