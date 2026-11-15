# Dependency and asset notes

Dependencies are installed separately through each volume's requirements
file. Their source trees and wheels are not bundled. Retain the licenses
and notices supplied by the dependency distributions. The pinned versions
include SymPy 1.14.0, mpmath 1.3.0 and, where required, NumPy 2.0.2.
The project's license does not replace any dependency's terms. Python and
TeX are separate runtimes; the TeX sources declare their required packages.

## Figure sources and attribution

- The profile plot in `03_III_Brane_Preliminaries/latex/chapter-III.8/figures/profile.pdf` was
  generated for this project with PGFPlots. Its plotting source is
  `03_III_Brane_Preliminaries/figure_sources/profile_source.tex`.
- The braid diagram in `18_XVIII_Worldsheet_Constructions_of_Quantum_Field_Theory/latex/ch03_wilson_knots/figures/diagram.png`
  was drawn for this project to display the declared braid and smoothing
  conventions. Its editable source is `18_XVIII_Worldsheet_Constructions_of_Quantum_Field_Theory/figure_sources/diagram.svg`.
- XI.5 uses the linear-chain geometric construction of Katz, Mayr and Vafa,
  *Mirror Symmetry and Exact Solution of 4D N=2 Gauge Theories I* (1997),
  Sections 2.1 and 5.2 and Figure 7,
  [arXiv:hep-th/9706110](https://arxiv.org/abs/hep-th/9706110).
  Figures XI.5.1–XI.5.4 are project-specific TikZ diagrams of the chapter's
  explicit four-column geometry, bridge charges, parameter assignments and
  retained subfan. They do not reproduce the source paper's artwork.
  Retain the chapter's construction attribution.

Primary research papers are cited rather than bundled. A citation identifies
a source; it does not confer rights to redistribute that source. Figure
sources and other manuscript materials retain the terms in [RIGHTS.md](RIGHTS.md).
