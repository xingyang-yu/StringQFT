# Use the multiuse textbook

This guide describes version `1.0`. Download the release or clone the
[repository](https://github.com/xingyang-yu/StringQFT). Start in a directory
containing the volume folders `01_I_Supersymmetric_Field_Theory_2D-10D/` through `18_XVIII_Worldsheet_Constructions_of_Quantum_Field_Theory/` and this guide.

## Read and choose a route

Open [the volume index](VOLUMES.md). Choose a volume and use its `README.md`
and `chapters.json` for reading, retrieval, tools and exercise entry points.
The public numbering differs from the
historical Volume 0 arXiv notes. Use public IDs with this package.

The example below uses public Volume V, *Topological String Preliminaries*.
Read its opening prerequisites and Chapter 8 for the multicover convention.
The example checks a finite positive-degree series on one free ray; it does
not establish that arbitrary input data are a physical spectrum.

The commands below use the main branch directory names. In the archived
`v1.0` download, use `V/` for the Volume V directory.

## Set up Volume V

From the directory containing `05_V_Topological_String_Preliminaries/`, create a Python environment. No API key
or hosted service is needed. Python 3.9 or later is supported by this pilot;
the pinned packages must be available to the selected interpreter.

```sh
cd 05_V_Topological_String_Preliminaries
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

The Volume V sequence was tested on macOS with Python 3.9.6, SymPy
1.14.0 and mpmath 1.3.0 installed from PyPI into a new venv with no inherited
site-packages. Other platforms/interpreters and other-volume dependency
installations have not been tested.

TeX is needed only to rebuild the PDF, using the environment in the volume
guide. The instructions here use the supplied PDF and Python files.

## Retrieve, calculate and call a tool

Open `StringQFT_Volume_V.pdf`, or follow its chapter index. Then run:

```sh
python rag/retrieve.py "multicover winding sine pole" --limit 1
python calculate.py 8
python agent/example.py
```

The first command returns the TeX passage and PDF citation for section
`V.8.3`. It retrieves source text; it does not generate an answer. The second
prints a finite exact coefficient table. The third retrieves the convention,
inverts an example coefficient table and checks the forward replay. Its
returned primitive values are `5` and `-2`, with `forward_roundtrip: true`.
See `agent/tools.json` for JSON tool inputs and their finite domains.

## Prepare an exercise submission

Read `benchmark/PROTOCOL.md` and `benchmark/tasks.json`. Each task states its
question, public ID, allowed answer format and scoring mode. To practice the
submission envelope, use the explicitly published demo `V.8.E1`:

```sh
python - <<'PY'
import json
from pathlib import Path
worked = json.loads(Path('exercises/worked-V.8.E1.json').read_text())
Path('submission-demo.json').write_text(
    json.dumps({worked['exercise']: worked['answer']}, indent=2) + '\n')
print('Prepared submission-demo.json from the public worked example')
PY
```

This copies a worked answer to teach the format. It is not an independent
solution and earns no benchmark score. For other exercises, write your own
responses using their schemas. Give the JSON to your instructor/evaluator;
the public package contains no private scoring service. Structured scoring
and written derivation review are separate. Record permitted books and tools:
the textbook and calculation examples already contain some exercise results.
Contact [Xingyang Yu](https://github.com/xingyang-yu) for solution/access
requests; this guide does not promise a response time or access grant.

## Use another volume or report a problem

Return to the series directory and open the chosen volume's `README.md`.
Install its own `requirements.txt`; commands, domains and scoring coverage
vary by volume. A shared protocol does not mean every task is automatically
graded. Training samples remain outside the public package.

For a correction, include the public volume/section or task ID, PDF hash,
command, Python/package versions, expected behaviour and actual output.
Use the author contact above until a public issue tracker is designated.
Original code and content have different reuse terms. Consult the
[CC BY content grant](CONTENT_LICENSE.md) and [scope](CONTENT_LICENSE_SCOPE.json)
for the 47 selected files; other materials retain their terms.

See [evaluator access and result interpretation](EVALUATION.md) for the
separate private grading requirements and chapter-batch examples.
