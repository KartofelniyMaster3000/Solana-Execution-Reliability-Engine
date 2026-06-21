import {
    Connection,
    Transaction,
    VersionedTransaction,
    SendOptions,
    TransactionInstruction,
    ComputeBudgetProgram
} from '@solana/web3.js';

export interface SteeConfig {
    maxRetries: number;
    basePriorityFee: number;
    cuPaddingFactor: number; // e.g., 1.2 for +20%
}

export class SteeExecutor {
    private connection: Connection;
    private config: SteeConfig;

    constructor(connection: Connection, config?: Partial<SteeConfig>) {
        this.connection = connection;
        this.config = {
            maxRetries: 3,
            basePriorityFee: 10000,
            cuPaddingFactor: 1.2,
            ...config
        };
    }

    /**
     * Intercepts standard connection calls to inject the STEE pipeline.
     * Overrides connection.sendTransaction programmatically.
     */
    public static intercept(connection: Connection, config?: Partial<SteeConfig>): SteeExecutor {
        const executor = new SteeExecutor(connection, config);
        const originalSend = connection.sendTransaction.bind(connection);

        connection.sendTransaction = async (
            transaction: Transaction | VersionedTransaction,
            signers: any[],
            options?: SendOptions
        ): Promise<string> => {
            return executor.execute(transaction, signers, options, originalSend);
        };

        return executor;
    }

    /**
     * The primary entrypoint for stateful transaction execution.
     */
    public async execute(
        transaction: Transaction | VersionedTransaction,
        signers: any[],
        options?: SendOptions,
        fallbackSend?: Function
    ): Promise<string> {
        console.log("[STEE] Intercepted transaction broadcast request.");

        // 1. Pre-flight simulation & scoring
        const simResult = await this.simulate(transaction);
        const riskScore = this.score(simResult);

        console.log(`[STEE] Calculated pre-flight risk score: ${riskScore.toFixed(4)}`);

        if (riskScore < 0.5) {
            // Safe to send directly
            const sendFn = fallbackSend || this.connection.sendTransaction.bind(this.connection);
            return sendFn(transaction, signers, options);
        }

        // 2. Failure or high-risk detected -> Apply state mutations (Self-Healing)
        console.log("[STEE] High risk score or simulation failure detected. Mutating transaction state...");
        const mutatedTx = await this.mutate(transaction);

        // 3. Post-mutation simulation (Hard Gate Verification)
        const postSimResult = await this.simulate(mutatedTx);
        if (!postSimResult.success) {
            throw new Error(`[STEE] Hard Gate Failure: Post-mutation simulation failed: ${postSimResult.error}`);
        }

        console.log("[STEE] Post-mutation simulation passed. Executing transaction via safe lane...");
        const sendFn = fallbackSend || this.connection.sendTransaction.bind(this.connection);
        return sendFn(mutatedTx, signers, options);
    }

    private async simulate(transaction: Transaction | VersionedTransaction): Promise<{ success: boolean; error?: string; cuConsumed: number }> {
        try {
            // Mocking the simulateTransaction execution wrapper over @solana/web3.js
            const sim = await this.connection.simulateTransaction(transaction as any);
            if (sim.value.err) {
                return { success: false, error: JSON.stringify(sim.value.err), cuConsumed: sim.value.unitsConsumed || 0 };
            }
            return { success: true, cuConsumed: sim.value.unitsConsumed || 0 };
        } catch (err: any) {
            return { success: false, error: err.message, cuConsumed: 0 };
        }
    }

    private score(sim: { success: boolean; cuConsumed: number }): number {
        const f_sim = sim.success ? 0.0 : 1.0;
        const u_cu = Math.min(sim.cuConsumed / 1400000.0, 1.0);
        const c_rpc = 0.6; // Mock network congestion
        const s_slip = 0.2; // Mock slippage risk
        return (f_sim * 0.5) + (c_rpc * 0.2) + (u_cu * 0.2) + (s_slip * 0.1);
    }

    private async mutate(transaction: Transaction | VersionedTransaction): Promise<Transaction | VersionedTransaction> {
        if (transaction instanceof VersionedTransaction) {
            // Versioned transaction blockhash refresh
            const { blockhash } = await this.connection.getLatestBlockhash();
            transaction.message.recentBlockhash = blockhash;
            return transaction;
        }

        // Standard transaction mutation: Refresh blockhash & add CU / Priority Fees instructions
        const { blockhash } = await this.connection.getLatestBlockhash();
        transaction.recentBlockhash = blockhash;

        // Apply Compute Budget changes programmatically
        const modifyComputeUnits = ComputeBudgetProgram.setComputeUnitLimit({
            units: 300000
        });
        const addPriorityFee = ComputeBudgetProgram.setComputeUnitPrice({
            microLamports: Math.round(this.config.basePriorityFee * 1.5)
        });

        transaction.instructions.unshift(modifyComputeUnits, addPriorityFee);
        return transaction;
    }
}
