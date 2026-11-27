# StringQFT

Textbook infrastructure for reading, source retrieval, finite calculations,
agent tools and open-book practice in string constructions of quantum field
theory. Version `1.0` is available from the
[public repository](https://github.com/xingyang-yu/StringQFT) and [v1.0 release](https://github.com/xingyang-yu/StringQFT/releases/tag/v1.0).
The dataset is available on [Hugging Face](https://huggingface.co/datasets/xingyang-yu/StringQFT).
The companion paper, [**StringQFT: A Multiuse Textbook Resource for AI-Assisted Theoretical Physics**](https://arxiv.org/abs/2611.23225), is available as arXiv:2611.23225. See [paper and citation details](PAPER.md).

## Choose a starting point

| Goal | Start here |
| --- | --- |
| Read the textbook | [Volume index and prerequisites](VOLUMES.md) |
| Run the worked example | [Volume V quickstart](QUICKSTART.md) |
| Retrieve passages or call calculation tools | [Quickstart commands](QUICKSTART.md), then the chosen volume guide |
| Prepare exercise answers | [Question coverage](BENCHMARK.md) and [evaluation access](EVALUATION.md) |
| Understand training use | [Content reuse terms](CONTENT_LICENSE.md); the private training examples are not included |
| Cite or report a correction | [Citation guide](CITATION.md) and [contribution guide](CONTRIBUTING.md) |

See [scientific qualifications](EVIDENCE.md) for the compact evidence labels
used in the textbooks.

## Volumes

| Volume | Title |
| --- | --- |
| I | [Supersymmetric Field Theory (2D-10D)](01_I_Supersymmetric_Field_Theory_2D-10D/README.md) |
| II | [Physical String Preliminaries](02_II_Physical_String_Preliminaries/README.md) |
| III | [Brane Preliminaries](03_III_Brane_Preliminaries/README.md) |
| IV | [Geometry Preliminaries](04_IV_Geometry_Preliminaries/README.md) |
| V | [Topological String Preliminaries](05_V_Topological_String_Preliminaries/README.md) |
| VI | [D-Branes at Orbifold Singularities](06_VI_D-Branes_at_Orbifold_Singularities/README.md) |
| VII | [Toric Singularities and Brane Tilings](07_VII_Toric_Singularities_and_Brane_Tilings/README.md) |
| VIII | [M2-Brane Probes and 3d SCFTs](08_VIII_M2-Brane_Probes_and_3d_SCFTs/README.md) |
| IX | [Hanany–Witten Constructions and Brane Dynamics](09_IX_Hanany-Witten_Constructions_and_Brane_Dynamics/README.md) |
| X | [Brane Webs and Magnetic Quivers](10_X_Brane_Webs_and_Magnetic_Quivers/README.md) |
| XI | [Type IIA Geometric Engineering](11_XI_Type_IIA_Geometric_Engineering/README.md) |
| XII | [Type IIB Geometric Engineering](12_XII_Type_IIB_Geometric_Engineering/README.md) |
| XIII | [M-Theory Geometric Engineering](13_XIII_M-Theory_Geometric_Engineering/README.md) |
| XIV | [F-Theory: Geometric Dictionary and Four-Dimensional Theories](14_XIV_F-Theory_Geometric_Dictionary_and_Four-Dimensional_Theories/README.md) |
| XV | [F-Theory: Six-Dimensional Theories, SCFTs and Little String Theory](15_XV_F-Theory_Six-Dimensional_Theories_SCFTs_and_Little_String_Theory/README.md) |
| XVI | [M5-Brane Theories and Class S](16_XVI_M5-Brane_Theories_and_Class_S/README.md) |
| XVII | [Protected Structures and Further M5 Compactifications](17_XVII_Protected_Structures_and_Further_M5_Compactifications/README.md) |
| XVIII | [Worldsheet Constructions of Quantum Field Theory](18_XVIII_Worldsheet_Constructions_of_Quantum_Field_Theory/README.md) |

Directory names on the main branch include the volume number and title.
The archived `v1.0` release retains its original Roman-numeral directory names.
The volume and question identifiers are unchanged.

## Contents and scope
Each volume provides a reading PDF, build sources, section retrieval data,
question inventory and bounded calculation tools. Public volume IDs I–XVIII
identify this edition; they differ from historical working labels.

The release contains 190 chapters, 3,795 PDF pages, 1,371 retrieval sections,
1073 individual question entries and 19 tools. Of these questions, 499
have automatic finite-answer scoring; 573 require manual assessment and
1 is a public worked demo. See [coverage](BENCHMARK.md). These counts describe available artifacts, not automatic coverage of
every formula or exercise. Local lexical retrieval returns cited source
passages. Tool outputs establish their documented finite calculations under
stated assumptions. Neither service generates a complete physics solution.

The exercises are open-book. Selected examples and tool outputs are public;
reference answers, grading controls and the score adapter remain private.
Prepare submissions using each volume's benchmark protocol. Scoring requires
separately supplied evaluator access. See [known issues](KNOWN_ISSUES.md).

Use the [citation guide](CITATION.md), [contribution guide](CONTRIBUTING.md),
[reuse boundaries](RIGHTS.md), [dependency and asset notices](THIRD_PARTY_NOTICES.md)
and [changelog](CHANGELOG.md). Original selected code uses Apache-2.0.
The author adopted [CC BY 4.0 for 47 selected content files](CONTENT_LICENSE.md),
including the retrieval corpora and selected exercises. The exact scope and
remaining content terms are in RIGHTS.md; this specific grant takes precedence
over older blanket reserved-rights wording for the covered expression.

Drafted with AI assistance under the supervision of Xingyang Yu (于兴洋).
Corrections and maintenance are reviewed by the author. No response-time,
hosted-service or release-date commitment is implied by this release.

The [evaluator guide](EVALUATION.md) explains private access and score
interpretation. The Volume V quickstart has passed a fresh isolated
dependency install on the platform recorded in QUICKSTART.md.
