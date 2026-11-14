# Exercise submissions and evaluation

This guide applies to `1.0`. The public package provides question
statements, answer formats and selected worked examples. It supports offline
reading, retrieval, calculation and preparation of JSON responses.

Reference answers and automated scoring software are distributed separately.
For access, contact the author as described in [CONTRIBUTING.md](CONTRIBUTING.md).
No hosted scoring endpoint or automatic access grant is currently available.
An evaluator needs the matching question version, scoring software, its
required dependencies and a rubric for the written derivations.

## Prepare a submission

Follow the selected volume's `benchmark/PROTOCOL.md` and task schema.
An individual answer is keyed by its public question ID. The optional wrapper
has exactly `submission` and `reasoning`; `reasoning` is a string for human
assessment. A chapter batch uses a key such as `V.8.exercises` with an object
keyed by the desired `V.8.E...` IDs. Do not submit a question both ways.
Previously supported chapter field objects use the documented group mapping.

Some questions require additional choices or data from the instructor; their
statements identify this requirement. Obtain those inputs before attempting
or evaluating the affected questions.

## Interpret results

Automatic results are `accepted`, `rejected` or `missing` per question.
Chapter totals aggregate the same question units; a chapter batch adds no
extra points. Written reasoning requires human assessment, even when its
associated finite answer passes an automatic check.

Volume V has 43 automatically assessed questions. Submitting one correct
answer gives one accepted and 42 missing questions. Report the number of
submitted questions alongside the score. The public `V.8.E1` demonstration
teaches the submission format and earns no point.

These exercises are open-book: public examples and tool outputs can overlap
with answers. Record the permitted references and tools for each evaluation.
The public package contains 499 questions with automatic finite-answer
scoring, 573 questions for manual assessment and one demonstration. These
counts describe the inventory, not a model-performance result or automatic
verification of complete physical derivations.
