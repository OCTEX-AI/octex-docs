# Octex research · v0.14

**Can one GPU multiplication serve both inference and proof of work?** This repository brings together the public design, CPU observations and proposed GPU tests for [Octex](https://octex.ai), a research project by Vitesse Technologies EST.

The development network is private. The 64 numbered pilots through 0.66 ran on CPUs. GPU execution, live model service and wall energy savings remain unverified.

## Read the research

| Publication | What to look for |
| --- | --- |
| [Whitepaper v0.14](https://octex.ai/Octex-Whitepaper-v0.14.pdf) | How the protocol separates inference receipts from mining proofs. Pages 26–27 describe the shared calculation and energy test. |
| [Research roadmap](https://octex.ai/research/Octex-Pilots-0.51-0.100-Roadmap.pdf) | The sequence from CPU testing to GPU validation. Pages 15–16 define the decision for Pilot 0.71. |
| [Verification study](https://octex.ai/research/verification/Octex-Verification-Study.pdf) | How a simulated verifier handled invalid claims, delayed proofs and test credits. |
| [CPU co-execution study](https://octex.ai/research/coexecution/Octex-Coexecution-Study.pdf) | What two local block replays showed and why matching values leave physical reuse unresolved. |

## Inspect the evidence

For the classifier replay, the recovered layer was available after 1.09 seconds. A second local node accepted the block after 21.96 seconds. For the other model layer the corresponding times were 1.13 and 22.42 seconds. These were single CPU observations measured from proof startup. They cannot estimate time to first token for a live language model.

The [duplicate control](data/coexecution/control.csv) produced identical evidence when both calculations ran independently. To establish physical reuse on a GPU, the experiment must also trace the calculation and check how a deliberate change affects each consumer.

- [Review the 64 numbered pilots](data/pilots.csv) alongside the [original methods and limitations](https://octex.ai/research/README.md).
- [Inspect the supplementary replay data](data/coexecution/README.md). The replays sit outside the numbered series.
- [Read the proposed GPU decision criteria](PILOT-0.71.md). The next hardware step is [Pilot 0.67](https://octex.ai/roadmap#pilot-67).

## Check the files

The PDFs link to the project website. The seven files in the data folder match the public results at [octex.ai](https://octex.ai/research/README.md) on 15 December 2026. Run this command with Python 3.10 or newer to verify the data checksums, pilot sequence and reported observations.

```sh
python3 -B check.py
```

This check verifies the published records. Independent hardware replication remains open. Please [report corrections](https://octex.ai/contact) with the document version and page or data row.
