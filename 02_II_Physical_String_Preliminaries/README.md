# StringQFT Volume II · Physical String Preliminaries

[Reading PDF](StringQFT_Volume_II.pdf)

| Chapter | PDF | Exercise entries |
| --- | --- | ---: |
| II.1 | [Chapter opening](StringQFT_Volume_II.pdf#page=5) | 6 |
| II.2 | [Chapter opening](StringQFT_Volume_II.pdf#page=21) | 6 |
| II.3 | [Chapter opening](StringQFT_Volume_II.pdf#page=35) | 5 |
| II.4 | [Chapter opening](StringQFT_Volume_II.pdf#page=50) | 5 |
| II.5 | [Chapter opening](StringQFT_Volume_II.pdf#page=63) | 5 |
| II.6 | [Chapter opening](StringQFT_Volume_II.pdf#page=77) | 5 |
| II.7 | [Chapter opening](StringQFT_Volume_II.pdf#page=93) | 6 |
| II.8 | [Chapter opening](StringQFT_Volume_II.pdf#page=108) | 6 |
| II.9 | [Chapter opening](StringQFT_Volume_II.pdf#page=124) | 5 |
| II.10 | [Chapter opening](StringQFT_Volume_II.pdf#page=140) | 5 |

Rebuild from `latex/` with `latexmk -norc -pdf -interaction=nonstopmode -halt-on-error StringQFT_Volume_II.tex`.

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
