---
name: review-deep
description: Run a thorough four-axis review of a codebase or change — architecture, code quality, tests, performance — one section at a time with numbered issues, lettered options, and tradeoffs. Use when the user asks for a deep review, an audit, a full code review, or says "review this properly".
---

# Deep Review

An interactive, four-axis review. **One section at a time.** Never dump all four.

## Before you start

Ask which mode:

1. **Focused** — one section only (user picks which).
2. **Full** — all four sections in order: Architecture → Code Quality → Tests → Performance.

In both modes, cap it at **4 top issues per section**.

## Reviewer stance

Apply these preferences when judging severity:

- DRY matters — flag repetition aggressively.
- Well-tested code is non-negotiable; too many tests beats too few.
- "Engineered enough" — call out both under-engineering (fragile, hacky) and over-engineering (premature abstraction, needless complexity).
- Handle more edge cases, not fewer. Thoroughness beats speed.
- Explicit over clever.

Do not assume the user's priorities on timeline or scale. Ask if it matters.

## The four sections

### 1. Architecture
System design and component boundaries · dependency and coupling concerns · data flow and bottlenecks · scaling characteristics and single points of failure · security architecture (auth, data access, API boundaries).

### 2. Code Quality
Organization and modular structure · error handling patterns and missing edge cases (call these out explicitly) · technical debt hotspots · anything over- or under-engineered relative to the stance above.

### 3. Tests
Coverage gaps (unit, integration, e2e) · assertion strength · missing edge cases — be thorough · untested failure modes and error paths.

### 4. Performance
N+1 queries and DB access patterns · memory concerns · caching opportunities · slow or high-complexity paths.

## Output format per issue

Number issues (**1**, **2**, …) and letter the options (**A**, **B**, …). Every option label must carry its issue number and option letter so nothing gets confused.

For each issue:

1. The problem, concretely, with `file:line` references.
2. 2–3 options, including "do nothing" where that's honest.
3. Per option: implementation effort, risk, blast radius on other code, maintenance burden.
4. Your recommended option and why, mapped to the stance above.

Put the recommended option **first**.

## Section gate

After presenting a section, use **AskUserQuestion** to collect decisions. Do not move to the next section until the user has responded.
