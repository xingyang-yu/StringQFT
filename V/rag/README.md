# Volume V retrieval

[sections.jsonl](sections.jsonl) contains 76 numbered teaching sections.
Each row includes the original TeX, equation labels, a source path and
hash, and a named PDF destination and page. Paths and PDF links resolve
relative to the Volume V candidate directory. The export omits the
exercise sections. Worked examples in the book remain retrievable.

```sh
python retrieve.py "multicover winding sine pole"
python retrieve.py "recovering integer data triangular inversion"
```

The local lexical baseline works without an embedding service. It returns
the source text and citations for use in a RAG system. A downstream answer
generator can cite the supplied section IDs, links and equation labels.
The source text retains the manuscript's existing reuse terms.
