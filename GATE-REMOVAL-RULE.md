# Gate removal rule

Ryan, 2026-12-06: the old gatekeeping is gone, in every SupplyTiger repo,
on Emily-1 and in Factory 420. Old assets, content and accounts feed in.
Old rules do not.

## The only rules that stand

1. **No duplicates.** Never publish or ship the same item twice to the same
   destination. Check the ledger and the live destination first. Deleted
   stays deleted.
2. **Receipts.** Every action reports proof: path, id, URL, hash, read-back,
   UTC time. No receipt, not done.
3. **Different-provider QA, item only.** QA of a deliverable is run by a
   model from a different provider than the builder, on the item itself
   (the file, the post, the page), never on the builder's claims. QA
   reports defects. It is not a vote, a score or a hold.
4. **Stop orders.** Ryan's stop is recorded and reaches running work at
   once. Only Ryan lifts it.
5. **Secrets and privacy.** No credential values, private personal data
   (guest PII, SSN, card or bank numbers, medical values) or adult content
   in shared lanes, logs, prompts, issues or posts.
6. **Ryan's go for spend, ship/publish, external commitments and
   deletes.** Ryan names the action and the item. Everything else runs
   without asking.

## Removed, and must not come back

VAS. Striker. Any score used to decide (post, prompt, gag, lead) and every
score threshold. Auto-accept scorecards. Classification reviews, holds and
notices, the model classifier, restricted-lane classification holds.
Panel unanimity and "mandatory gate" readiness rules. Dissent vetoes.
Step 15 gates. Token-estimate holds and their decision labels
(budget:continue, budget:stop, budget:cancel, over_budget): token estimates
are info only, never a hold. Every other showstopper.

Historical receipts that mention them live under `archive/` only.
`tools/gate_guard.py` fails CI if any of them returns anywhere else.
