# Solana Transaction Landing & Execution Rules

This document outlines the strict execution constraints and rules for processing Solana transactions under STEE.

---

## 🚨 Execution Rules

1. **Pre-flight Check**: Every transaction must undergo local simulation prior to landing attempts.
2. **Compute Unit Caps**: Compute Unit requests must contain a +15% margin of safety relative to the estimated usage in simulation to prevent Out of Compute Budget errors.
3. **Hard Gate Constraint**: A transaction is ONLY valid for broadcast if its most recent simulation succeeds.
   - `simulation.success == true`
4. **Lane Enforcement**: Route transactions to Jito Lane only when the risk score falls in the $0.5 \➔ 0.8$ range.
5. **No Double-Spend / Spams**: Block retry storms; if a transaction fails after applying the maximum allowable mutations, escalate to failure state.
