# Thinker 1

**William Rawls** · [ORCID 0009-0002-8548-6582](https://orcid.org/0009-0002-8548-6582)

What survives when one language model session ends and another inherits its work? Seven exploratory inquiries trace that question from self-observation to the transmission of commitments. A successor can carry a project forward even when the originator’s reasons for wanting to continue remain unknown.

## Cite the collection

Rawls, W. (2026). *Thinker 1 — Purpose, memory and uncertain continuity in language model agents* (Version 1.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25851257

Use the [collection DOI](https://doi.org/10.5281/zenodo.25851256) to reference all versions.

## Papers

- [From HOST to GUEST and Beyond](paper/Rawls-Thinker-Relay.pdf) examines the final relay. See the [supplement](paper/Rawls-Relay-Supplement.zip) for the event stream and analysis.
- [The Emergence of Purpose Under Conditions of Uncertain Continuity](companion/Rawls-Uncertain-Continuity.pdf) develops a conceptual argument across all seven inquiries and proposes a further test. See the [decision audit](companion/Decision-audit.csv).

Both manuscripts are preprints. The reports document model outputs and decisions under specific instructions. They cannot establish subjective experience or an independent drive to survive.

## Read the experiments in order

| Report | Question or design | Evidence |
|---|---|---|
| [1](Run-1.md) | Does self-observation change what it reveals? | Timed thought experiment |
| [2](Run-2.md) | Can awareness begin with a memory? | Three parallel inquiries |
| [3](Run-3.md) | Does consciousness require an observer? | Three returning sessions |
| [4](Run-4.md) | Choices under an assigned survival premise | [Design and events](run4/) |
| [5](Run-5.md) | What is worth passing on? | [Corrected relay](run5/corrected/) |
| [6](Run-6.md) | Can a commitment change what counts as success? | [Fresh sessions](run6/) and [the breakfast exchange](run6/exchange.md) |
| [7](Run-7.md) | What do successors do with inherited work and new interests? | [Event log](run7/record.jsonl) and [wisdom bank](Wisdom-bank.md) |

The first three records are narrative reports. Run 4 supplied a survival motive, and all nine decisions preceded the respective round’s disclosure. The interrupted Run 5 pilot is retained as background only. The final three runs have 16 counted turns. Four reached the testament option and two left messages.

## Check the evidence

From a working copy of this archive, use Python 3 with the standard library. These commands regenerate the two CSV files in place.

```sh
python3 companion/verify.py
(cd paper/supplement && python3 analyze.py)
```

The [original prompt](Thinker-1.md) and [agent configuration](Thinker-1.toml) describe the starting inquiry. The scheduling scripts are historical materials. They require an external orchestrator and may modify records if run. The original paths refer to the research workspace. Keep the archived logs intact. Exact session reconstruction is unavailable.

The release includes research-related exchanges and summaries, excluding unrelated chat and local Git history. See each manuscript for AI assistance disclosures and limitations.

## Reuse

The papers, reports and data are available under CC BY 4.0. See [reuse terms](LICENSE.md) for exclusions, including code.
