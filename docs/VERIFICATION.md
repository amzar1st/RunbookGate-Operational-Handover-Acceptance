# RunbookGate verification

Date: 9 December 2026. All live contract transactions below use GenLayer Studio's built-in accounts, **Normal (Full Consensus)**, Studionet chain 61999. This is development-network evidence, not production escrow validation.

## Automated verification

- `npm test`: 15 actual-contract behavioral tests with GenVM doubles and 6 JavaScript input/lifecycle tests pass.
- `npm run build`: TypeScript check and Vite production build pass.
- Browser QA and website publication: pending at this intermediate checkpoint.

## Live evidence

Contract: https://explorer-studio.genlayer.com/address/0x2bD488E1CA98d78AAc8371e32DcA679C06781843

| Step | Transaction hash | Result |
|---|---|---|
| Deploy | `0xe7a95fdf32d7512df97b691f8889c04320a6bfccf25d4367a736c66087865b5e` | Finalized successful; contract schema visible |
| Create handover 1 | `0x03a5712f7c3f9f607e26fff02bda146020eae27595960bd86e74dc23ddbd9155` | Finalized successful; 1 test GEN deposited |
| Developer approval | `0xc52e329a5101f5cae50b251f34822ae3efe5697c797e0248ae7a744fd257f6f1` | Finalized; live state approved true |
| Submit revision | `0xbbd7943b0c1bc74d2a8de0762dd687b8c83c43a7a5be4437ab9eff707022cf06` | Finalized; immutable source URL recorded |
| Review | `0xc821d8b344ed000020ee546c54e3df73e26f1cd83ac498e8549c27eecbd669e9` | Finalized; live state HANDOVER_COMPLETE, both criteria DOCUMENTED |

Source snapshot SHA-256: `be01d6740947aaa2dc8dd67f237ec29b11ffda6eabaf461aa8154adfeed21a02`.

Reviewed fixture: https://github.com/amzar1st/RunbookGate-Operational-Handover-Acceptance/blob/37fc945bc1540746fbd9574050e13568b1882c1f/docs/example-runbook.md

The fixture is a fictional service runbook. Its review establishes documentation completeness against the two sample criteria only; no command execution is claimed.

## Limits

GenVM doubles do not test decentralized consensus, atomic rollback or transfer delivery. The live complete review does test actual retrieval, LLM execution, validator consensus, quotation storage and outcome aggregation. Live challenge/resubmission, expiry refund and recipient-credit verification will be identified here after testing; do not infer them from unit test success.

Studio rejects fractional `Value (GEN)` inputs at client-side BigInt conversion. The website therefore prepares whole-number test GEN values. Numeric receipt statuses are normalized using the SDK's official mappings. Finalized execution errors remain failures.
