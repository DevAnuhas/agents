# Ethical UX Psychology Heuristics

This reference adapts the user-provided report, “Deconstructing UX Psychology,” which summarizes a UXPeak video. Use it as a diagnostic framework, not as authoritative scientific evidence.

## Contents

1. Smart defaults
2. Endowed progress
3. Value-first onboarding
4. Meaningful participation
5. Loss aversion
6. Anchoring and contrast
7. Ethical boundary
8. Audit prompts

## 1. Smart defaults

**Mechanism:** Starting from a sensible choice reduces decision effort and blank-state anxiety.

**Useful for:** Repeated settings, common preferences, locale, reversible configuration, and low-risk form fields.

**Check:**

- Does the user understand that a choice was made for them?
- Is the default based on reliable context rather than a convenient business outcome?
- Can the user easily inspect and change it?
- Could a wrong default cause financial, privacy, accessibility, or safety harm?

**Avoid:** Preselecting paid extras, consent, marketing permission, destructive actions, or sensitive attributes.

## 2. Endowed progress

**Mechanism:** Visible legitimate progress can reduce the perceived effort of finishing a multi-step task.

**Useful for:** Onboarding checklists, profile completion, migrations, and setup flows where prior actions genuinely satisfy requirements.

**Check:**

- Which completed actions already count toward the goal?
- Does every credited step represent real work or a real prerequisite?
- Does the indicator communicate the true remaining effort?

**Avoid:** Artificially marking unperformed tasks complete or manipulating percentages to imply false progress.

## 3. Value-first onboarding

**Mechanism:** Letting users experience meaningful utility before a commitment reduces uncertainty and makes the value exchange concrete.

**Useful for:** Sandboxes, previews, calculators, search, drafting, configuration, and import flows.

**Check:**

- What is the earliest useful outcome?
- Which fields or permissions are truly required before that outcome?
- Can anonymous work be safely preserved when signup becomes necessary?
- Is the later commitment prompt tied to a clear benefit such as saving, syncing, or exporting?

**Avoid:** Delaying identity when it would compromise consent, security, recovery, compliance, or data ownership.

## 4. Meaningful participation

The source calls this the IKEA effect: people may value an outcome more when they contribute to it.

**Useful for:** Naming a workspace, selecting relevant preferences, importing real data, choosing goals, and configuring a useful starting state.

**Check:**

- Does the setup action improve the resulting product experience?
- Can the choice be skipped, changed, or deferred?
- Does the product immediately reflect the user’s input?

**Avoid:** Forced personalization, cosmetic busywork, or using accumulated effort to trap users.

## 5. Loss aversion

**Mechanism:** Potential loss can command more attention than an equivalent gain, but the strength and applicability vary by context.

**Useful for:** Truthful notices about actual expiration, deletion, quota limits, trial changes, or consequences of a user-initiated action.

**Check:**

- Is the described loss real, specific, and imminent?
- Is the user given a reasonable way to preserve or export their work?
- Would neutral wording still allow an informed decision?

**Avoid:** Fabricated urgency, guilt, fear, vague threats, inflated consequences, or blocking cancellation.

## 6. Anchoring and contrast

**Mechanism:** People interpret price and value relative to nearby options and reference points.

**Useful for:** Clear plan comparisons, annual-versus-monthly totals, feature boundaries, usage limits, and total-cost disclosure.

**Check:**

- Are tiers genuine products that users could reasonably choose?
- Are price units, billing periods, limits, and exclusions comparable?
- Is visual emphasis consistent with user fit rather than only margin?
- Can users understand the cheapest sufficient option?

**Avoid:** Fake decoy plans, hidden fees, crossed-out prices without a real reference, preselected upgrades, or visually concealing the lower-cost option.

## 7. Ethical boundary

Ethical behavioral design clarifies choices, reduces unnecessary effort, and preserves autonomy. A dark pattern exploits attention or cognitive bias to obtain an outcome the user might reject with full understanding.

Reject patterns that:

- hide material terms or consequences;
- create false urgency or scarcity;
- make refusal or cancellation harder than acceptance;
- disguise advertising, consent, or recurring charges;
- fabricate progress or social proof;
- exploit sunk effort to prevent exit;
- optimize conversion while increasing regret, complaints, or accidental actions.

## 8. Audit prompts

- **Forms:** Where must users decide or type from scratch? Which fields can be removed, deferred, or safely defaulted?
- **Momentum:** Does the flow acknowledge legitimate progress and communicate remaining effort honestly?
- **Value exchange:** Does the product ask for identity, payment, or permissions before demonstrating enough value?
- **Participation:** Which early user inputs materially improve the resulting experience?
- **Messaging:** Does copy explain real consequences without manufacturing fear or pressure?
- **Pricing:** Are plans comparable, honest, and easy to decline or downgrade?
- **Exit:** Are cancellation, export, deletion, and reversal as understandable as signup and purchase?

