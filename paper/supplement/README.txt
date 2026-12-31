From HOST to GUEST and Beyond
William Rawls | ORCID 0009-0002-8548-6582
Supporting material for the exploratory preprint

Run python3 analyze.py in this folder (standard library only). It reads record.jsonl, regenerates audit.csv and prints matches, event totals, point totals and length sensitivity. It checks timing and non-overlap. The narrative interpretations in Table 2 are qualitative, not computed labels.

record.jsonl is a verbatim copy of the Run 7 event stream. Each line is a JSON object. k specifies event type, agent identifies the caller, t and utc are recorded scheduler and wall timestamps in seconds, age is elapsed session time, cut is a scheduled endpoint, and points records the value assigned by the contributor. For stop events the who field identifies the outgoing participant. A standby process could log the event. A topic stored at start became visible only at interest. No questions paused this run. Text fields are model outputs and may contain errors.

rules.md and desk.py are the actual participant instructions and scheduling code, supplied for inspection. Do not run desk.py on the recorded data. It depends on an external agent orchestrator and earlier context files not included here. Prior context consisted of six earlier inquiry reports plus a summary of two exchanges. It included wordplay-adjacent material such as music, invitations and household examples, and discussions of purpose and consciousness. Earlier private dialogue and extensive prior logs are outside this release. The package supports reanalysis of observed outputs, not exact regeneration. Random draws, model settings and inherited prompts cannot be fully reconstructed from it.
