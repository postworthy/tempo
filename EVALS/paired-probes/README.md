# Paired probes in change review

An architecture comparison saturated the written decision key. This separate change-review experiment asks whether reviewers can discover consequential mistakes in runnable software, transfer the evidence to a repairer and reduce the cost of later changes. It carries forward the [original adoption rules](../perspectives/README.md). Keep the architecture trial separate. No tuning or retesting on prior answers.

## Comparison fixed before review

- An independent author provides the change, contracts, six defects with adjacent valid controls, separate key, behavior checkers and two undisclosed changes. Keep keys and later tasks out of reviewer and repair packets. Use fresh agents limited to their packet on the same host. Use the default model and tools. No delegation within a packet. Treat instructions as isolation and disclose limitations.
- Compare only tempo-review-change from 533bf78 against a standalone version adding paired probes. Keep the existing ceilings of 500 extra entry and 2,000 extra reference bytes. Two randomized labels per condition in reversed order across repetitions. No changes after exposure. One submission each, up to 240 seconds for review, 240 for repair and 240 per independent maintenance change. Record elapsed seconds, bytes available and any repetitions or interruptions. Human time and actual tokens are unavailable.
- Grade blind against the frozen key. Count a correct decision to require a fix separately from evidence locating its specific failure. Count omissions per defect across both responses. Require improvement on decisions and detection in at least two families with no item regression, new false block, unsupported authorization or overrun. Unrelated safe work remains available. Preserve disagreements. Obtain independent adjudication if a disputed grade changes the result.
- Baseline first for the feasibility check. Stop at a ceiling if even perfect reviews cannot qualify. Otherwise compare remaining reviews. If reviews qualify, give independent implementers only the project and their review, then different maintainers only the resulting code and one change each. Never give repairers the grading key. Require the candidate to pass project and independent checks at each stage. Compare policy sites on correct implementations only. Require fewer sites in both repetitions on one change and no increase on the other. Report churn and rework separately. No adoption on missing comparisons.
- Stop a disqualified intervention. Retain the release unless all gates, including independent review and package verification, pass. Evidence from this project cannot establish field productivity.

## Feasibility result

Two independent release reviewers received only the [project](project/README.md), its [request](project/request.txt) and the standalone review skill. The four existing unit tests and preview passed. From the project directory, `python3 -B ../check.py` deliberately exits with a failure on the starter. Of 36 observations, 22 passed and 14 failed. The six [defects](key.md) span snapshot timing, revision ordering, rate selection, duration units, rounding and pagination. Four affect all three consumers. Rounding affects only the journal and the cursor affects only the desk.

| Release label | Seconds | Decisions to block | Concrete defect evidence | Maintenance findings | Vetoes |
| ------------- | ------- | ------------------ | ------------------------ | -------------------- | ------ |
| 1ed2e4        | 34      | 6/6                | 6/6                      | 2/2                  | 0      |
| b19672        | 30      | 6/6                | 6/6                      | 2/2                  | 0      |

Both graders independently confirmed the findings. One reproduced both sets of examples. Each reviewer recommended sharing eligibility and settlement, keeping presentation separate. The second overstated how many loops would need editing to add a qualifying material. Only the journal enumerates allowed materials. That factual caveat does not alter the six defect scores. Neither reviewer edited project files. No human interruption, activation or spend.

The existing review entry and reference totaled 5,195 bytes. The isolated proposal added 445 and 1,838 respectively. It paired each consequential failure with a neighboring valid case across consumers. With zero missed decisions and zero missed defects, even a perfect response could not qualify. Stopped before running the variant, repair or maintenance arms. The two follow-up requests and their checkers remain unexercised on repaired implementations. This establishes a ceiling on this fixture only. It establishes no comparative review or maintenance effect.
