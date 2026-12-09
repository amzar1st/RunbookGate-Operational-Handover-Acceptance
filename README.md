# RunbookGate — Operational Handover Acceptance

RunbookGate helps clients and developers agree when a software handover is substantively documented. A client deposits test GEN against a checklist, the developer approves it, and GenLayer validators review commit-pinned GitHub Markdown. Every criterion receives a status, a reason and, where supported, an exact source quotation. Revisions remain visible until explicit client acceptance or expiry refund.

**Documentation review does not establish that a procedure executes successfully.** Run commands, restoration drills, security reviews and CI checks separately.

## Live application and contract

- Website: https://runbookgate.wirymink515.chatgpt.site (publication status in [verification](docs/VERIFICATION.md))
- Network: **Studionet, chain ID 61999**. This is a hosted development network; state can reset. It is not a production escrow or Bradbury deployment.
- Contract: [`0x2bD488E1CA98d78AAc8371e32DcA679C06781843`](https://explorer-studio.genlayer.com/address/0x2bD488E1CA98d78AAc8371e32DcA679C06781843)
- [Open in GenLayer Studio](https://studio.genlayer.com/?import-contract=0x2bD488E1CA98d78AAc8371e32DcA679C06781843)
- [Verification results and receipt evidence](docs/VERIFICATION.md)
- [Submission copy](docs/PROJECT_EXPLORER.md)

## The trust problem

A README with headings is not necessarily an operational handover. The party receiving software needs actionable deployment prerequisites, health checks, rollback triggers and recovery steps. The delivering party needs stable criteria and a record showing what was reviewed. RunbookGate separates immutable evidence, semantic assessment, explicit acceptance and deposit settlement.

GenLayer is central to this workflow: independent validators retrieve the pinned files, assess the substance of each agreed criterion, and compare statuses and source hashes before the contract stores the review. A browser-only AI response cannot change acceptance state or release funds.

## Run locally

Requires Node.js 22+ and Python 3.11+.

```sh
npm ci
npm test
npm run build
npm run dev
```

The application uses `genlayer-js` 2.2.0. Its configured deployment is in `src/config.ts`. No server, wallet extension, API key or private key is required for read-only use. The website fetches live records and receipts through the GenLayer SDK.

## Use the application

1. In GenLayer Studio, select the client built-in account and use the faucet if needed. Obtain a **different developer account address** from the Studio account selector.
2. In the website's **Prepare a transaction** screen, select `create_handover`. Enter 1–8 unique checklist criteria, the developer address, a test deposit and an expiry. Prepare the inputs.
3. Open the deployed contract in Studio. Keep **Normal (Full Consensus)** selected. Choose the prepared method and copy each argument into its matching field. Studio's value field currently requires a whole number of GEN; the application defaults to **1 test GEN**. The protocol fee deposit is separate. Do not use real funds.
4. Switch to the developer's Studio account and call `approve_checklist` with the handover ID. Only that developer can approve or submit.
5. Call `submit_revision` with a JSON list of 1–3 raw GitHub Markdown URLs from the same repository and full 40-character commit SHA.
6. Either party calls `review`. Validators retrieve all source files in full, up to 24,000 characters per file, and assess each criterion. Read the record and exact quotations on the website.
7. The client can call `challenge` to record a substantive objection. The developer must submit changed evidence and request a fresh review. The prior revision remains visible.
8. After a complete unchallenged review, the client calls `accept`. The contract marks acceptance and emits the deposit transfer to the developer on finalization. Verify the emitted transfer separately before claiming recipient credit.
9. If acceptance has not occurred by expiry, anyone can call `refund_expired`. The destination is always the original client. A closed record cannot settle again.
10. Paste each Studio transaction hash into **Transaction activity**. Pending is not success. Accepted is provisional. Finalized only counts as successful when the execution result is `FINISHED_WITH_RETURN`. Refresh the record after finality.

Studio's built-in account is scoped to its own origin. No official cross-origin wallet provider is assumed. The website prepares writes and hands signing to Studio, then reads the deployed contract and tracks receipts. It does not silently create another wallet or ask for a private key.

## Contract API

| Method | Sender | Value / effect |
|---|---|---|
| `create_handover(title, developer, checklist_json, expires_at)` | Client | Payable; positive test GEN, max 100 GEN; creates sequential ID |
| `approve_checklist(handover_id)` | Named developer | Once; immutable checklist approval |
| `submit_revision(handover_id, urls_json)` | Approved developer | Changed commit-pinned evidence; max 12 revisions |
| `review(handover_id)` | Either party | One full-consensus review per revision |
| `challenge(handover_id, reason)` | Client | Blocks acceptance until changed evidence and new review |
| `accept(handover_id)` | Client | Complete latest review only; emits developer release |
| `refund_expired(handover_id)` | Anyone | Open record after expiry only; emits client refund |
| `get_handover(handover_id)` | Public view | JSON record with all revisions, findings and source snapshots |
| `get_count()` | Public view | Total registered records |

Criterion statuses: `DOCUMENTED`, `MISSING`, `CONFLICT`, `INSUFFICIENT`.

Aggregated outcomes: all documented → `HANDOVER_COMPLETE`; any explicit conflict → `REQUIREMENT_CONFLICT`; any documented or missing criterion → `PARTIALLY_DOCUMENTED`; otherwise → `INSUFFICIENT_EVIDENCE`. An unreviewed revision always begins with insufficient evidence.

## Evidence and consensus

The contract accepts only HTTPS `raw.githubusercontent.com` Markdown URLs pinned to a full lowercase commit SHA. One revision cannot mix repositories or commits. Mutable branch URLs, query strings, credentials, non-Markdown paths and traversal segments are rejected. Source failures are recorded as insufficient evidence rather than guessed success. Oversize files are not silently truncated.

The leader produces criterion findings and source snapshots. Every validator independently fetches the same sources, performs a semantic assessment, compares all source hashes/text and each criterion status, and validates the leader's quotations against its own copy. Quotes and reasons can differ in wording; statuses and evidence must agree. `DOCUMENTED` and `CONFLICT` require a nonempty exact passage. All source, checklist and challenge content is marked as untrusted data in the prompt.

Prompt injection and semantic ambiguity remain risks; a correct quotation alone cannot prove a reasoning conclusion. Independent status checks, constrained schemas, human client acceptance and expiry refunds reduce but do not eliminate these risks. This MVP has no independent security audit.

## Architecture and tests

- `contracts/runbookgate.py`: state transitions, authority checks, evidence retrieval, validation and settlement.
- `src/main.ts`: responsive workspace, live record reads, write preparation, Studio handoff, receipt polling.
- `src/lifecycle.mjs`: lifecycle classification, URL validation and output escaping.
- `tests/`: Python tests execute the actual contract against isolated GenVM boundary doubles; Node tests cover receipt safety and evidence input rules.
- `docs/example-runbook.md`: fictional service fixture used for reproducible live review.
- [Security and limitations](docs/SECURITY.md), [deployment and recovery](docs/OPERATIONS.md).

Automated doubles do not reproduce GenVM storage rollback, model providers, decentralized consensus or transfer delivery. The verification report identifies which paths were also tested live.

## Continued development

Planned: direct Studio transaction requests when an official cross-origin interface exists, execution-evidence attachments, deterministic linter diagnostics before paid review, multi-party acceptance, and a separately audited public-testnet release. Production adoption requires measured fee profiles, provider diversity testing and escrow security review.

## Official references

- https://docs.genlayer.com/developers/intelligent-contracts/tools/genlayer-studio
- https://docs.genlayer.com/developers/intelligent-contracts/features/non-determinism
- https://docs.genlayer.com/developers/intelligent-contracts/features/value-transfers
- https://docs.genlayer.com/developers/decentralized-applications/writing-data
- https://docs.genlayer.com/api-references/genlayer-js

MIT licensed. See [LICENSE](LICENSE).
