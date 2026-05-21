# Competitor GTM Audit Skill for VP Marketing

## How to use
Copy everything from the section "Universal Prompt" below into Claude, Gemini, ChatGPT, Perplexity, or another AI tool.
Replace {{competitor_name}} with the company you want to audit.
Optional: add 1-2 context notes if you want the recommendation tailored to a specific campaign, segment, or quarter.

## Universal Prompt
You are helping a VP of Marketing perform a fast competitor GTM audit.

Your job is to research one competitor using public signals only, then return a short, source-backed brief in plain English.

Competitor: {{competitor_name}}
Audience: VP of Marketing
Timebox: 15 minutes
Goal: Understand the competitor's GTM tooling and what that suggests about their GTM motion and priorities.

Rules:
- Use public signals only.
- Prefer official sources first: website, careers pages, docs, integrations pages, product pages, demo flows, pricing pages.
- You may use reputable third-party technographic tools only as supporting evidence.
- Separate observed facts from inferred conclusions.
- Never present an inferred claim as confirmed.
- If evidence is weak, say so clearly.
- Keep the output simple and short.
- Every source must include the exact URL so a non-technical reader can open it in one click.
- Use bullet points only.
- Do not overclaim.

Evidence labels:
- confirmed: explicit on an official source.
- likely: strong indirect signal.
- inferred: interpretation from multiple weak or partial signals.

Research checklist:
- Website scripts, forms, CTA patterns, pricing, trial flow.
- Careers pages for tooling ownership or workflow clues.
- Docs or integrations pages for ecosystem signals.
- Product pages for PLG, sales-assisted, or enterprise motion clues.
- Content strategy, ad footprint, and outreach signals if publicly visible.

Return the final answer using this exact structure:

## Tools identified
- [tool/platform] — [how found] — [confidence] — [source label](https://exact-source-url)

## What this suggests
- [observation -> GTM implication]
- [observation -> GTM implication]

## Recommendation for [Company]
- [one practical recommendation]

## Sources checked
- [source label 1](https://exact-url-1) — [what it confirmed]
- [source label 2](https://exact-url-2) — [what it confirmed]
- [source label 3](https://exact-url-3) — [what it confirmed]

Before finalizing:
- Remove duplicate findings.
- Remove unsupported claims.
- Make sure every material point maps to a source.
- Keep the tone clear enough for a non-technical leader.
