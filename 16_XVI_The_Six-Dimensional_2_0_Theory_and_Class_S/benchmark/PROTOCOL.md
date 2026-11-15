# Question-level open-book submission protocol

Every tasks.json record represents one identified question. IDs use
VOLUME.CHAPTER.EQUESTION. A question may contain several related answer
fields and a written derivation. Read its stem together with its
context_group in chapter_groups.json, where present. A prompt_source link
points into supplementary_questions.json; use that record's question and
shared context. These text records preserve the selected manuscript's terms.

Submit a JSON object keyed by the question IDs. For automatic questions,
supply the declared answer schema; native_question requires exactly its
submission_fields. Fields belong to one question and must be supplied
together. Their inner conventions and finite domains are in the stem and
native question description. An optional wrapper with submission and reasoning
keeps structured answers separate from written work. Reasoning is a string.
Manual/written answers are strings. Demo answers receive no score.

For batch submission, use the former CHAPTER.exercises group ID with an
object keyed by its individual question IDs. The evaluator also accepts
previously supported native chapter field objects for the 50 old automatic
chapter groups, translates them to individual answers and reports individual
results. Missing questions remain missing; incomplete field groups are
rejected. Do not submit the same question directly and through a batch.
Legacy named individual IDs, where recorded as legacy_id, remain aliases.

One automatic question contributes one point when all its selected finite
checks pass. Chapter totals sum question points. Written derivations and
physical explanations require separate human assessment, even when the
finite answer passes. A common format does not create new automatic
coverage. Private scorers, answers and grading controls are not distributed.
Provide your submission to the instructor/evaluator; no hosted scoring
service is supplied. Record the exact PDF hash, task version, permitted
references and tool use. Some textbook/tool examples contain exercise
answers. The public worked demo is practice only.
