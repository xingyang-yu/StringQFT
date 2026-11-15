# StringQFT Volume XIII · M-Theory Geometric Engineering

[Reading PDF](StringQFT_Volume_XIII.pdf)

| Chapter | PDF | Exercise entries |
| --- | --- | ---: |
| XIII.1 | [Chapter opening](StringQFT_Volume_XIII.pdf#page=5) | 5 |
| XIII.2 | [Chapter opening](StringQFT_Volume_XIII.pdf#page=23) | 9 |
| XIII.3 | [Chapter opening](StringQFT_Volume_XIII.pdf#page=43) | 5 |
| XIII.4 | [Chapter opening](StringQFT_Volume_XIII.pdf#page=61) | 7 |
| XIII.5 | [Chapter opening](StringQFT_Volume_XIII.pdf#page=82) | 9 |
| XIII.6 | [Chapter opening](StringQFT_Volume_XIII.pdf#page=101) | 8 |
| XIII.7 | [Chapter opening](StringQFT_Volume_XIII.pdf#page=118) | 7 |
| XIII.8 | [Chapter opening](StringQFT_Volume_XIII.pdf#page=140) | 5 |
| XIII.9 | [Chapter opening](StringQFT_Volume_XIII.pdf#page=161) | 8 |
| XIII.10 | [Chapter opening](StringQFT_Volume_XIII.pdf#page=181) | 8 |
| XIII.11 | [Chapter opening](StringQFT_Volume_XIII.pdf#page=197) | 10 |

Rebuild from `latex/` with `latexmk -norc -pdf -interaction=nonstopmode -halt-on-error StringQFT_Volume_XIII.tex`.

Use the [open-book exercises](benchmark/tasks.json) and the [scoring protocol](benchmark/PROTOCOL.md) with this PDF. Some derivations or results appear in the text. Record allowed tools and sources when reporting scores.

For entries marked manual, assess the derivation and final result separately. Structured answers can be scored using the private reader where indicated. [Contact Xingyang Yu](https://github.com/xingyang-yu) to request complete solutions.

Run `python rag/retrieve.py "search terms"` to retrieve LaTeX passages and PDF anchors.

Run `python agent/tool.py < agent/example.json` in an environment with the pinned dependencies. See [tool inputs](agent/tool.json) for the calculation scope.

Original Python code is covered by [Apache-2.0](LICENSE-APACHE-2.0). The manuscript, PDF, figures and exercise text are free to read. All rights reserved.

Question-level assessment uses `benchmark/tasks.json` and the common
`benchmark/PROTOCOL.md`. Chapter groups batch these same individual IDs.
See the series [coverage table](../BENCHMARK.md) for verified automatic
coverage. Supplementary question text, when linked, retains its original
manuscript terms; the specific existing CC BY grant still covers previously
selected expression.
