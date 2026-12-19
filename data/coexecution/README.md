# Octex · Can one calculation serve two jobs?

Vitesse Technologies EST · 15 December 2026 · Supplement to the CPU pilots

## What the experiment found

Both CPU runs recovered the intended layer before a second local node accepted the block. Both deliberately corrupted proof copies failed. Computing the answer separately still produced identical signed evidence. A transcript alone cannot tell how often a worker performed the calculation.

[Study PDF](https://octex.ai/research/coexecution/Octex-Coexecution-Study.pdf) · [Whitepaper](https://octex.ai/whitepaper#coexecution) · [Proposed comparisons](https://octex.ai/roadmap#coexecution)

## Reading the data

Import pilot and case identifiers as text. In recovery.csv, 04 identifies Pilot 0.4 and 50 identifies Pilot 0.50. Each file records an additional experiment outside the numbered series.

### blocks.csv

Each row is one proof run on a fresh temporary chain with the private genesis. Two node processes ran on the same host with the same implementation. Each chain ended at height one. Both proofs used the V3 worker interface. Times in seconds run from launching the prover, including worker startup. The first timestamp records when the observer loaded and checked the recovered layer, including classification in 0.4. The second records process completion and the third records observed peer acceptance. These single observations cannot estimate latency percentiles, time to first token, throughput or network finality.

The 1,024 × 2,048 and 128 × 2,048 signed operands were masked with the challenge. The masked bytes matched the Rust prover input. We checked 16 cumulative INT32 planes at 128-term intervals against a separate INT64 computation. Each job produced 131,072 recovered sums and 4,096 transcript tiles. All 1,024 classifier predictions matched the reference, including 58 mistakes. Pilot 0.50 replayed a layer for 240 examples with four rows each and 64 padding rows. All 8,192 padding sums were included. No new accuracy score was computed for 0.50.

The work digest is a study-specific SHA-256 commitment to the job key and ordered tile hashes. The block ID and whole-block SHA-256 identify different objects. We checked the header and public commitment, then flipped one bit at the zero-based block offset in the proof field. A fresh isolated node rejected the modified proof at height zero. It then accepted the unchanged block and returned the original bytes. This is a local replay using the same software. Public summary data omit proof bytes, binaries, raw inputs, private logs and credentials.

### recovery.csv

Time in milliseconds for correcting the same captured masked sum. The dense NumPy INT32 baseline multiplies out both full correction products. The grouped implementation collects signed contributions by their rank-128 indices before multiplying the smaller matrices. Timings include grouping, casting and allocation. Each case used two warm-up pairs followed by eight measured pairs in shuffled order with each method first four times. We limited numerical thread pools to one. Each output was checked outside the timer. No GPU, proof, input preparation, verification, power or end-to-end service time enters this comparison.

### control.csv

We changed the low bit of the final INT32 prefix at row zero, column zero in host memory. When both consumers read that buffer, one recovered value and one tile hash changed. Running two multiplications produced identical unmodified evidence. Changing only one copy affected just its consumer. This tests data flow at the host boundary. Demonstrating reuse on the GPU still needs an instruction trace and an intervention before the device outputs diverge.

### claims.csv

A separate same-host process checked the frozen model, all 131,072 product values and all 1,024 predictions, with eight ordered response chunks and signed receipts. The harness pinned the work digest and challenge from the first CPU replay. It simulated 38 decision scenarios, including successful flows, refusal, dispute and replay. All 33 expected refusals occurred. No test moved funds or awarded a pairing bonus. Identical separately recomputed values also passed. This finite suite cannot measure attacks outside the cases tested. A remote dishonest gateway, validator collusion and delivery to a real customer remain open.

### queue.csv

A separate simulation sent 12 synthetic streams through a scheduler with one active proof and one waiting slot. Eleven receipts qualified for simulated credit. Three proof requests encountered a full queue. Counts describe events and can overlap. No language model, live payments or wall meter took part.

## What would change the conclusion?

Run 0.67 on the RTX 3080 first. Check a GPU-assisted block and independent replication, then serve a real model. For Pilot 0.71, match quality, completed requests and difficulty-weighted accepted work. Measure total wall energy including all hosts, transfers, retries, verification and final queue drain. Compare with the best eligible separate run. Proposed criteria include at least 10% repeatable savings, retention of both standalone rates at 90% or more and p95 time to first token below one second with at most 10% overhead. The team has no measured GPU result, physical attestation, revenue estimate or energy saving from these tests.

Download [the data ZIP](https://octex.ai/research/coexecution/Octex-Coexecution-Data.zip) and its [SHA-256](https://octex.ai/research/coexecution/Octex-Coexecution-Data.zip.sha256).
