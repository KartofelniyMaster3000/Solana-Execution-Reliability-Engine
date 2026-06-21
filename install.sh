#!/usr/bin/env bash
# install.sh
# Setup and validation script for Solana Auditor Lifecycle Skill.

set -e

echo "=============================================="
echo "Solana Auditor Lifecycle Skill"
echo "Skill Initialization & Setup"
echo "=============================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[-] Error: python3 is required but not installed." >&2
    exit 1
fi

echo "[+] Python 3 detected."

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "[+] Creating virtual environment (.venv)..."
    python3 -m venv .venv
fi

# Activate virtual environment
source .venv/bin/activate || .venv/Scripts/activate

# Verify script syntax
echo "[+] Validating Python helper scripts syntax..."
python3 -m py_compile commands/run_linter.py
python3 -m py_compile commands/generate_report.py
python3 -m py_compile skill/audit_pipeline.py

# Run the test pipeline
echo "[+] Running test audit pipeline..."
python3 skill/audit_pipeline.py

echo "[+] Validation completed successfully! Solana Auditor Skill is ready."
echo "=============================================="
