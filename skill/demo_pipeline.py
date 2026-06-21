#!/usr/bin/env python3
"""
demo_pipeline.py
Automated decision and self-healing execution pipeline demo.
"""
import sys
import json

LANE_THRESHOLDS = [
    (0.2, "Fast Lane (Direct standard RPC)"),
    (0.5, "Safe Lane (CU optimized + dynamic priority fee)"),
    (0.8, "Jito Lane (MEV-protected block engine bundle)"),
    (1.1, "Self-Healing / Retry Lane (Payload adjustment & RPC escalation)")
]

def calculate_risk_score(f_sim, c_rpc, u_cu, s_slip):
    return (f_sim * 0.5) + (c_rpc * 0.2) + (u_cu * 0.2) + (s_slip * 0.1)

def route_lane(risk_score):
    for limit, lane_name in LANE_THRESHOLDS:
        if risk_score < limit:
            return lane_name
    return LANE_THRESHOLDS[-1][1]

def run_simulation(tx_payload):
    print("\n--- [Step 1] Running Transaction Pre-flight Simulation ---")
    print(f"Simulating payload: '{tx_payload}'")
    
    f_sim = 0
    errors = []
    consumed_cu = 15000
    
    if "fail" in tx_payload.lower():
        f_sim = 1
        errors.append("InstructionError: Custom(6001)")
        print("[!] Pre-flight simulation returned execution errors.")
    else:
        print("[+] Pre-flight simulation succeeded.")
        
    if "congest" in tx_payload.lower():
        consumed_cu = 280000
        print("[!] High Compute Unit profile detected in simulation.")
        
    return f_sim, errors, consumed_cu

def evaluate_decision_engine(tx_payload, congestion_level, slippage_factor):
    f_sim, errors, consumed_cu = run_simulation(tx_payload)
    u_cu = min(consumed_cu / 1400000.0, 1.0)
    risk_score = calculate_risk_score(f_sim, congestion_level, u_cu, slippage_factor)
    
    print("\n--- [Step 2] Applying STEE Risk Scoring ---")
    print(f"  Simulation Status Factor (F_sim): {f_sim}")
    print(f"  RPC Congestion Factor (C_rpc):    {congestion_level}")
    print(f"  CU Pressure Ratio (U_cu):        {u_cu:.4f} ({consumed_cu} units)")
    print(f"  Slippage Volatility (S_slip):    {slippage_factor}")
    print(f"  ------------------------------------------------")
    print(f"  Calculated Risk Score:           {risk_score:.4f}")
    
    lane = route_lane(risk_score)
    print(f"\n--- [Step 3] Lane Routing Decision ---")
    print(f"  Selected Pathway: {lane}")
    
    return risk_score, lane, errors, consumed_cu

def simulate_self_healing(errors, current_cu, current_fee_rate, tx_payload):
    print("\n--- [Step 4] Triggering Self-Healing Loop ---")
    print(f"Initial execution failed due to: {errors}")
    print("[+] Step A: Fetching fresh blockhash.")
    
    new_cu = int(current_cu * 1.20)
    print(f"[+] Step B: Mutating compute limit: {current_cu} -> {new_cu} CUs (+20% padding).")
    
    new_fee_rate = int(current_fee_rate * 1.5)
    print(f"[+] Step C: Mutating prioritization fee: {current_fee_rate} -> {new_fee_rate} micro-lamports/CU.")
    
    print("[+] Step D: Alternating target RPC endpoints for failover redundancy.")
    
    # Hard Gate Check
    post_mut_sim_fail = 0
    if "fatal" in tx_payload.lower():
        post_mut_sim_fail = 1
        
    execution_status = "failed" if post_mut_sim_fail else "success"
    signature = "5hKzP8Wxf112938AaB26dYnSqHw198G3XmP9v7Lq1cR6sW" if not post_mut_sim_fail else ""
    
    output_state = {
        "risk_score": 0.76 if "congest" in tx_payload.lower() else 0.12,
        "lane": "Self-Healing",
        "initial_simulation": {
            "success": False,
            "error": errors[0],
            "compute_units": current_cu
        },
        "mutations_applied": [
            f"Compute Unit limit increased to {new_cu} (+20%)",
            f"Priority fee escalated to {new_fee_rate} micro-lamports/CU (1.5x)",
            "Refreshed stale transaction recentBlockhash",
            "Rotated connection client to fallback RPC node-02"
        ],
        "post_mutation_simulation": {
            "success": not post_mut_sim_fail,
            "error": "InstructionError: Revert" if post_mut_sim_fail else None,
            "compute_units": new_cu
        },
        "execution": {
            "status": execution_status,
            "signature": signature
        },
        "hard_gate": {
            "passed": not post_mut_sim_fail,
            "reason": "Post-mutation simulation succeeded." if not post_mut_sim_fail else "Post-mutation simulation failed."
        }
    }
    
    print(json.dumps(output_state, indent=2))
    return output_state

def main():
    print("====================================================================")
    print("Solana Self-Healing Transaction Execution Engine (STEE) Demo")
    print("====================================================================")
    
    tx_payload_1 = "Swap 100 SOL for USDC on Orca - fail on congestion"
    risk, lane, errors, cu = evaluate_decision_engine(
        tx_payload=tx_payload_1,
        congestion_level=0.7,
        slippage_factor=0.8
    )
    
    simulate_self_healing(["TransactionTimeout: Signature status unconfirmed after 15s"], cu, 50000, tx_payload_1)
        
    print("\n\n>>> DEMO 2: Simple SOL Transfer on Idle Network <<<")
    tx_payload_2 = "Transfer 1.5 SOL to public key HFqBE5rx"
    risk, lane, errors, cu = evaluate_decision_engine(
        tx_payload=tx_payload_2,
        congestion_level=0.05,
        slippage_factor=0.0
    )
    print("[OK] Transaction submitted and confirmed directly via Fast Lane.")

if __name__ == "__main__":
    main()
