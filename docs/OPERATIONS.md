# Deployment, rollback and maintenance

## Prerequisites

Node.js 22+, Python 3.11+, repository write access, GenLayer Studio with two distinct built-in test accounts, and static HTTPS hosting. Keep account keys inside Studio. No application secret is needed.

## Deploy the application

Run `npm ci`, `npm test` and `npm run build`. Publish `dist/` as static assets. Ensure `src/config.ts` points to the verified contract, matching RPC and chain ID. Do not substitute a Studio development preview RPC under a Studionet chain definition. Open the deployed URL and verify a record, a finalized receipt and prepared input generation.

## Deploy the contract

Upload `contracts/runbookgate.py` to GenLayer Studio, select Normal (Full Consensus), and deploy with the built-in account. Do not deploy unchanged source again. Wait for finalized successful execution, inspect the deployed code, and record the address and receipt. Use a fresh source version and migration plan for any contract changes.

## Recovery and rollback

If a website release breaks live reads or preparation, revert the frontend source to the last verified revision, rebuild and republish its static assets. Preserve the contract address and network configuration. Verify `get_count`, an existing `get_handover`, and a finalized successful receipt before announcing recovery. If the RPC is unavailable, display the read error; do not replace live state with an unlabeled fixture or report a timeout as transaction failure.

If a transaction's receipt is unavailable, resume tracking the same hash. Do not resubmit until its status is known. Failed execution does not establish that a deposit transfer occurred. After acceptance or refund, inspect emitted transfer results separately.

If Studionet resets, retain the old deployment evidence as historical, mark it unavailable, and deploy to the current supported network only after confirming the reset. Update configuration and all evidence links together. Do not imply the old address still has state.

## Maintenance

Review SDK and official network documentation before upgrades. Run contract and lifecycle tests plus a production build after dependency changes. Run a full consensus fixture review after changes affecting evidence or SDK behavior. Monitor network errors and client-side receipt handling. Keep submission claims aligned with the verification report.
