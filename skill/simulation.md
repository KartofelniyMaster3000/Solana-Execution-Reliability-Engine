# STEE: Pre-flight Simulation & Risk Scoring

Before any transaction is executed, it must undergo simulation to check for logical errors and estimate required resources.

---

## 🔬 Pre-flight Simulation

STEE simulates transactions locally using the client connection:
- Checks if the transaction will fail due to:
  - Account locks / congestion.
  - Invalid signature permissions.
  - Slippage tolerances exceeded.
  - Instruction failures (e.g., custom program error code).

---

## 🧠 Risk Scoring Model

The **Risk Score ($R$)** is calculated using:

$$R = (F_{\text{sim}} \times 0.5) + (C_{\text{rpc}} \times 0.2) + (U_{\text{cu}} \times 0.2) + (S_{\text{slip}} \times 0.1)$$

- **Simulation Failure ($F_{\text{sim}}$)**: 1 if failed, 0 if succeeded.
- **RPC Congestion ($C_{\text{rpc}}$)**: Saturation level of write-locked accounts ($0.0 \➔ 1.0$).
- **CU Utilization ($U_{\text{cu}}$)**: Compute unit pressure ratio ($0.0 \➔ 1.0$).
- **Slippage Volatility ($S_{\text{slip}}$)**: DeFi slippage threshold risk ($0.0 \➔ 1.0$).
