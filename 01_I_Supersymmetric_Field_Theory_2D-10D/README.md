# StringQFT Volume I · Supersymmetric Field Theory (2D-10D)

[Reading PDF](StringQFT_Volume_I.pdf)

| Chapter | PDF | Exercise entries |
| --- | --- | ---: |
| I.1 | [Chapter opening](StringQFT_Volume_I.pdf#page=5) | 3 |
| I.2 | [Chapter opening](StringQFT_Volume_I.pdf#page=25) | 3 |
| I.3 | [Chapter opening](StringQFT_Volume_I.pdf#page=46) | 3 |
| I.4 | [Chapter opening](StringQFT_Volume_I.pdf#page=80) | 3 |
| I.5 | [Chapter opening](StringQFT_Volume_I.pdf#page=119) | 3 |
| I.6 | [Chapter opening](StringQFT_Volume_I.pdf#page=147) | 3 |
| I.7 | [Chapter opening](StringQFT_Volume_I.pdf#page=178) | 3 |
| I.8 | [Chapter opening](StringQFT_Volume_I.pdf#page=199) | 4 |
| I.9 | [Chapter opening](StringQFT_Volume_I.pdf#page=227) | 3 |

Rebuild from `latex/` with `latexmk -norc -pdf -interaction=nonstopmode -halt-on-error StringQFT_Volume_I.tex`.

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
