# Pilot 0.71 · How to decide whether shared execution saves energy

**Proposed protocol, v0.14.** The hardware tests are pending. First, Pilot 0.67 must check RTX 3080 arithmetic against the CPU reference. The seven comparisons below belong to a single later pilot.

## Keep the workload comparable

Fix the prompts, arrival schedule, hardware, power limits, run lengths and quality criteria before testing. Match completed answers, quality and accepted work weighted by difficulty. Count whole-system wall energy across every participating host, including transfers, verification, retries, idle time and the work left after the last answer.

| Test | Measurement |
| --- | --- |
| 0.71a · Inference alone | Measure useful output tokens per second, answer quality, latency and energy. |
| 0.71b · Mining alone | Measure accepted difficulty-weighted work per hour, including time to finish the last proof. |
| 0.71c · Separate INT8 | Tune inference and mining independently on the same GPU. Confirm two calculations. |
| 0.71d · Shared INT8 | Trace one result to both consumers. Change it before either read and check both effects. |
| 0.71e · Alternative split | Compare eligible alternatives, including FP16 inference with mining. Keep the lowest-energy eligible split across 0.71c and 0.71e. |
| 0.71f · Duplicate control | Give each path its own copy. Changing one calculation must affect only its consumer. The trace must identify both calculations. |
| 0.71g · Validation | After shorter trials qualify, randomize paired trials across 24 hours. Repeat independently and retain failures. |

## Require all three findings

1. **Independent integrity.** Verify answer delivery and mining separately. Require exact arithmetic agreement with the CPU and zero accepted invalid claims across the declared test cases. Report the number tested and every failure.
2. **Physical reuse.** Require evidence that the inference and proof paths consumed the same physical result. Match the predicted effects in both 0.71d and 0.71f. Matching transcripts alone cannot establish reuse.
3. **Repeatable performance.** Compare matched runs using the limits below. Compute wall energy savings as one minus shared wall energy divided by the best eligible split's wall energy.

| Measure | Required | Stretch |
| --- | ---: | ---: |
| Wall energy saved vs. best eligible split | ≥ 10% | ≥ 25% |
| Output token rate vs. inference alone | ≥ 90% | ≥ 98% |
| Accepted work per hour vs. mining alone | ≥ 90% | ≥ 100% |
| Client p95 time to first token in every shared block | < 1 s | < 1 s |
| Increase in p95 time to first token vs. inference alone | ≤ 10% | ≤ 5% |
| Increase in p95 response time vs. inference alone | ≤ 10% | ≤ 10% |
| Increase in p95 gap between tokens vs. inference alone | ≤ 10% | ≤ 10% |

The full uncertainty interval must satisfy each required limit. A crossed limit or unmatched workload makes the comparison inconclusive. Any failed or inconclusive requirement keeps the public testnet on hold. Publish failures alongside successful runs.

[Roadmap, pages 15–16](https://octex.ai/research/Octex-Pilots-0.51-0.100-Roadmap.pdf) · [Whitepaper, pages 26–27](https://octex.ai/Octex-Whitepaper-v0.14.pdf) · [Online protocol](https://octex.ai/roadmap#coexecution)
