# StringQFT Volume V · Topological String Preliminaries

Read the [196-page volume](StringQFT_Volume_V.pdf) and use the
[chapter index](CHAPTERS.md) for PDF links, exercises and commands.
[Machine-readable chapter index](chapters.json)
The exercise files include the problem statements and the submission
schema for each structured question. Written questions ask
for a derivation or explanation. The chapter's typeset exercise may ask
for additional written work alongside the structured submission.
Where the PDF refers to `questions.json`, use the corresponding
`exercises/V.N.json` file in this package. Submit the JSON to the
instructor or evaluator for grading.

The [GV multicover worked example](exercises/worked-V.8.E1.json) shows
the explanation and answer for V.8.E1. Complete solutions are available
privately on request. [Contact Xingyang Yu](https://github.com/xingyang-yu).

The textbook develops examples that supply all or part of some exercise
answers. These include the flat-map table in V.1, the quintic recurrence
and mirror computations in V.3–4, the Koszul example in V.6, multicover
examples in V.8 and the genus-three contractions in V.10. Use this exercise
collection for practice and open-book evaluation. Screen individual tasks
against the text before using them to assess independent derivation.

## Evaluation, retrieval and agent tools

- [Open-book benchmark](benchmark/PROTOCOL.md)
- [Section retrieval](rag/README.md)
- [Exact GV calculation tools](agent/README.md)

## Run a calculation

From this directory, with Python 3.9 or later:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python calculate.py 8
```

Use `python calculate.py N` with chapter number 1 through 10. The chapter
functions live in `calculations/`. The examples use exact arithmetic
within the assumptions stated in the book.

## Rebuild the PDF

From `latex/`, use TeX Live 2023 and Biber 2.19:

```sh
latexmk -norc -pdf -interaction=nonstopmode -halt-on-error StringQFT_Volume_V.tex
```

## Reuse

The original Python code in `calculate.py`, `calculations/`, `rag/` and `agent/` is covered
by the [Apache License, Version 2.0](LICENSE-APACHE-2.0). The manuscript,
typeset PDF, figures and exercise text are free to read and all rights
are reserved. Bibliographic references retain their original attribution.

Question-level assessment uses `benchmark/tasks.json` and the common
`benchmark/PROTOCOL.md`. Chapter groups batch these same individual IDs.
See the series [coverage table](../BENCHMARK.md) for verified automatic
coverage. Supplementary question text, when linked, retains its original
manuscript terms; the specific existing CC BY grant still covers previously
selected expression.
