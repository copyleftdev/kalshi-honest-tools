# Contributing

## What may live in this repo — the COMPETITOR TEST

Every tool or page must pass one question:

> **"If a direct competitor used this tool, would our expected trading profit go down?"**

- **NO**  → allowed. It stays at the *education / convenience / honesty* layer only.
- **YES** → **forbidden.** It belongs in a private repo, never here.

This repo is top-of-funnel: it helps people understand Kalshi honestly. It is **not** where any
trading edge lives.

### NEVER in this repo

- Liquidity-incentive opportunity screening, competition/toxicity scoring, or capturable-share ranking
- Maker quoting, exit, or risk logic
- BRTI / settlement-index reconstruction or any calibration/disagreement model
- Any "where is the edge right now" output
- **Any credential, API key, private key, or `.env`** — this is a public repo

Public tools stay at *"understand the game honestly,"* never *"here is the mispricing."*
A fair-value helper that gets sharp enough to price the books we make markets in has crossed
the line — pull it.

## Practical rules

- Static only: no server, no secrets, no build-time credentials committed.
- Every stated number must be exact (verified) or clearly labelled illustrative — never fabricated.
- Keep the affiliate disclosure visible on every page.
