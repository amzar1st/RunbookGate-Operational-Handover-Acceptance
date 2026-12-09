# Security model and limitations

Only the named developer approves the checklist and submits revisions. Only the client challenges and accepts. Either party reviews. Expiry refunds are permissionless but always return value to the original client. Terminal state is saved before transfer emission. Every record can settle once.

Immutable commit URLs bind evidence to a Git object. SHA-256 records the exact retrieved UTF-8 text; it is not an attestation of repository ownership, documentation truth or command execution. All source files in a revision must be retrievable and within the size limit. The model cannot fetch arbitrary client-provided hosts through this contract.

All document, checklist and challenge content is untrusted. The prompt instructs models to ignore embedded commands; schema checks reject unknown outcomes and unsupported quotations. Validators independently assess statuses and source contents. This does not eliminate prompt injection or model disagreement. A malicious or incorrect conclusion with a real quotation may still occur. Client acceptance and external operational checks remain necessary.

A client can refuse acceptance even after a complete review; expiry refunds then return the deposit. The MVP is a client-controlled acceptance deposit, not an automatic developer payment guarantee. Clients should not treat the deposit as a dispute arbitration award.

Funds are emitted as an external value-transfer message on finalization. The UI labels emission separately from recipient credit. Inspect the transaction's triggered messages and destination balance. Never infer a delivered payout solely from accepted parent state. Studio simulates balances; this release is not verified for production custody.

No contract upgrade authority is exposed. Update the frontend configuration only after verifying a new deployment and documenting its migration. Never redeploy unchanged source to fix website content.

No private keys, shared signing credentials, backend signing endpoint or MetaMask permissions are used. The frontend cannot access Studio's origin-scoped built-in account. It hands signing to Studio explicitly. Transaction hashes and record IDs are saved locally in the visitor's browser; these are public identifiers.

For security reports, open a GitHub issue without including secrets. This project has not undergone an independent security audit.
