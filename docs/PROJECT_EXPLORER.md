# Project Explorer submission draft

**Project name:** RunbookGate

**One-liner:** Evidence-based operational handover acceptance with commit-pinned runbooks and GenLayer validator review.

**Primary topic suggestion:** Developer Tools. Choose the closest available portal category; exact taxonomy has not been verified. Secondary topic suggestions: documentation verification and escrow.

## Description

RunbookGate addresses a common delivery dispute: documentation is handed over, but the receiving team still lacks actionable deployment, rollback or maintenance procedures. A client creates an immutable checklist and test GEN acceptance deposit; the named developer approves the checklist and submits commit-pinned GitHub Markdown. GenLayer validators independently retrieve the sources, assess every requirement, agree on criterion statuses and record exact supporting passages. Deterministic contract logic aggregates HANDOVER_COMPLETE, PARTIALLY_DOCUMENTED, REQUIREMENT_CONFLICT or INSUFFICIENT_EVIDENCE. Clients can challenge findings, developers can submit changed revisions, and the complete history stays inspectable. Only explicit client acceptance of a complete unchallenged review emits the developer release; an open handover can refund the client after expiry.

The responsive website reads the deployed contract, displays evidence and revision history, prepares role-specific calls for GenLayer Studio's built-in account and tracks transaction execution through finality. It never asks for a private key. Documentation completeness remains distinct from proof that commands execute.

## Links

- Website: https://runbookgate.wirymink515.chatgpt.site
- Repository: https://github.com/amzar1st/RunbookGate-Operational-Handover-Acceptance
- Contract: https://explorer-studio.genlayer.com/address/0x2bD488E1CA98d78AAc8371e32DcA679C06781843
- Verification report: https://github.com/amzar1st/RunbookGate-Operational-Handover-Acceptance/blob/main/docs/VERIFICATION.md
- Contract source: https://github.com/amzar1st/RunbookGate-Operational-Handover-Acceptance/blob/main/contracts/runbookgate.py

## Reviewer path

Open the website, load handover 1, inspect its checklist, source quotations, SHA-256 snapshot and live state. Open Transaction activity and paste the review hash from the verification report. Use Prepare a transaction to inspect the Studio signing workflow. Follow the verification report for current live-test coverage and limitations.

## Deployment disclosure

This release is deployed on hosted **Studionet (61999)**, with simulated test balances. It is not a production payment system or a Bradbury/Clarke testnet deployment. Confirm the portal's current network eligibility before submission; eligibility has not been verified. Do not claim live paths beyond the verification report.
