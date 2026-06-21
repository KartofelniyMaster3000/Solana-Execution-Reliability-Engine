# Solana Program Invariant & Formal Verification Guidelines

Formal verification involves establishing mathematical bounds (invariants) that must hold true before and after the execution of any program instruction.

---

## 📐 Defining Invariants

An invariant is a condition that must remain true under any valid transaction sequence:

$$\text{Vault Token Balance} \ge \sum \text{User Deposited Ledger Balances}$$

### Example: Staking Vault Invariant
For a Solana staking contract:
- **State**: `TotalStaked` ledger tracking variable, and the real vault `TokenAccount` balance.
- **Invariant**: The token balance of the escrow vault must always be greater than or equal to `TotalStaked`. If `escrow.amount < TotalStaked`, the contract is insolvent.

---

## 🧪 Specification Checklist

When writing formal specifications for Solana contracts:
1. **Total Supply Invariance**: In token minting systems, `mint.supply` must equal the sum of all distributed token balances.
2. **Authorized State Transitions**: State transitions (e.g. `Active` ➔ `Paused` ➔ `Deprecated`) must only occur via authorized signer instructions.
3. **PDA Uniqueness**: Ensure program-derived addresses map one-to-one with user states to prevent collision exploits.
