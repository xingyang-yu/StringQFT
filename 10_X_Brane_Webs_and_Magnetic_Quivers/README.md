# StringQFT Volume X · Brane Webs and Magnetic Quivers

[Reading PDF](StringQFT_Volume_X.pdf)

| Chapter | PDF | Exercise entries |
| --- | --- | ---: |
| X.1 | [Chapter opening](StringQFT_Volume_X.pdf#page=5) | 5 |
| X.2 | [Chapter opening](StringQFT_Volume_X.pdf#page=26) | 5 |
| X.3 | [Chapter opening](StringQFT_Volume_X.pdf#page=49) | 4 |
| X.4 | [Chapter opening](StringQFT_Volume_X.pdf#page=71) | 5 |
| X.5 | [Chapter opening](StringQFT_Volume_X.pdf#page=91) | 5 |
| X.6 | [Chapter opening](StringQFT_Volume_X.pdf#page=112) | 6 |
| X.7 | [Chapter opening](StringQFT_Volume_X.pdf#page=131) | 5 |
| X.8 | [Chapter opening](StringQFT_Volume_X.pdf#page=154) | 5 |

Rebuild from `latex/` with `latexmk -norc -pdf -interaction=nonstopmode -halt-on-error StringQFT_Volume_X.tex`.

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
