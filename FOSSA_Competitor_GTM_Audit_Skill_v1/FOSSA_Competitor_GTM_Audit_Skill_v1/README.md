# [Company] Competitor GTM Audit Skill v1

## Purpose
This is an interview-safe Phase 1 skill pack for competitor GTM audits.
It is designed to help a GTM Engineer produce a source-backed brief in 15 minutes.

## What this is
- A portable skill pack that can be pasted into Claude, Gemini, ChatGPT, or Perplexity.
- A strict evidence model with confidence labels.
- A final output template for VP of Marketing-friendly summaries.
- A Python runner that converts validated research notes into the final markdown brief.

## What this is not
- Not a full scraping platform.
- Not a browser agent.
- Not autonomous research without review.

## Recommended use
1. Pick a competitor.
2. Use the SYSTEM_PROMPT and USER_PROMPT_TEMPLATE in your AI tool.
3. Collect evidence into `research_notes.json` using the schema in `evidence_schema.json`.
4. Run `audit_runner.py` to generate the final markdown brief.
5. Review the brief before sharing.

## Files
- `skill_spec.yaml`: portable skill definition.
- `SYSTEM_PROMPT.md`: core operating instructions.
- `USER_PROMPT_TEMPLATE.md`: fill-in template for each audit.
- `OUTPUT_TEMPLATE.md`: target output shape.
- `evidence_schema.json`: strict JSON contract for evidence.
- `research_notes.sample.json`: sample validated input.
- `audit_runner.py`: markdown report generator.
- `15_min_runbook.md`: live interview workflow.
- `evidence_table_template.csv`: manual evidence capture sheet.

## Example
```bash
python audit_runner.py --input research_notes.sample.json --output aikido_audit.md
```
