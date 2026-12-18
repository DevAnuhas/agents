---
name: ux-psychology-audit
description: "Audit onboarding, forms, funnels, pricing, and empty states for cognitive friction using ethical behavioral UX. Use for UX psychology critiques."
---

# UX Psychology Audit

Evaluate how a product flow supports decision-making, motivation, trust, and user autonomy. Treat behavioral principles as hypotheses to test, not universal laws.

## Workflow

1. Establish the user, job to be done, flow boundary, business outcome, and available evidence. Label missing context instead of inventing it.
2. Map the flow from entry through value realization, effort, commitment, and exit or cancellation.
3. Read [references/heuristics.md](references/heuristics.md), then apply only the heuristics relevant to the observed flow.
4. For each issue, state:
   - the current interaction and user friction;
   - the applicable heuristic and why it fits;
   - whether the claim is observed, reported, or assumed;
   - the recommended change and expected behavioral effect;
   - the ethical risk or autonomy safeguard;
   - how to validate the change.
5. Prioritize recommendations by user impact, evidence confidence, implementation effort, and ethical risk.
6. Propose experiments with a primary metric and guardrails such as completion quality, reversals, complaints, cancellations, accessibility, and user trust.

## Constraints

- Reduce cognitive friction without hiding material information or steering users against their interests.
- Keep defaults visible, editable, reversible, and safe.
- Credit only real progress. Never fabricate completed steps or use deceptive progress indicators.
- Delay signup only where consent, security, data integrity, or regulation does not require earlier identity.
- Use customization to create genuine utility, not setup busywork.
- Describe real loss or expiration plainly. Never invent urgency, scarcity, penalties, or threatened loss.
- Present pricing tiers with accurate, comparable information. Do not recommend misleading decoys, preselected paid upgrades, or obscured cancellation.
- Do not repeat quantitative psychology claims as facts unless verified against a reliable source.
- Do not turn this audit into a visual-design review. Hand accepted UX direction to `ui-ux-pro-max` for interface treatment.

## Output

Return:

1. A concise diagnosis of the largest cognitive and trust barriers.
2. A flow audit table with step, friction, heuristic, evidence level, and ethical concern.
3. Ranked recommendations with expected effect and effort.
4. A validation plan with success and guardrail metrics.

