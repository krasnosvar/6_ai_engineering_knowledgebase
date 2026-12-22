# Repo Context & Conventions

## Правила с 17 декабря 2026 года

Сначала читай [план](../other/five_tracks.md). Он имеет приоритет над
старыми описаниями линейного курса и числами в исторических отчётах.
Пять треков используют ядро 0..4, выпуск 10 и защиту 12. Раздел 16
факультативный. Для CPU проверяй бюджет 16 ГБ без GPU. Для MODEL и
EMBEDDING отдельно проверяй наличие файлов и запуск с весами. API и CLOUD
по умолчанию офлайн. Не запускай платные проверки. Веди
[журнал](../other/course_review_plan.md) с условиями, пробелами и планом
следующего прохода. Пересматривай маршруты при изменении зависимостей.
В режиме статического обзора читай код без запуска. Сверяй задания
с решениями и проверками, отмечай, что осталось без измерений. Числа
из предыдущих прогонов ниже относятся к более ранним редакциям.

This is a Russian-language, from-zero-to-middle AI/LLM engineering **course**,
not a reference manual - the critical distinction from the sibling
`5_devops_sre_knowledgebase` repo in this series. Lessons build on each other
sequentially (each assumes only what earlier lessons taught); a reader is
meant to go through them in order, not jump in at an arbitrary topic.

The authoritative recipe for how to WRITE a lesson is `.agents/PROJECT_TASK.md`
(section "Как писать теорию"; moved out of the repo root on 2026-10-13 so the
root holds only what a learner needs) - read it before authoring any
new lesson. This file (`AGENTS.md`) captures structural/maintenance
conventions and lessons learned from auditing the repo; it does not replace
`PROJECT_TASK.md`'s content rules, it enforces them.

For a beginner-focused course review or rewrite, also use
`.agents/BEGINNER_REVIEW_PROMPT.md`. General Python is taught in the sibling
Python repository; link to the specific lesson instead of duplicating it.
Give a short contextual explanation when needed to understand an example.
For math restructuring and the section-by-section maintenance process,
see the same file's sections «План переработки математики» and
«Фиксация решений по разделам».
Section 0 is environment setup and Python diagnosis only. Section 1 starts
with an introduction to ML and why engineers need mathematics, followed by
mathematical concepts. The section README gives the new lesson order;
historical paths and counts below describe their original dates.

Latest review: section 1 was split into ordered math lessons. Section 2's
character n-gram and threshold explanations were corrected. Section 3's
gradient accumulation snippet is self-contained and its checkpoint example
restores the optimizer while noting the additional state needed. The RAG
vector-store lesson distinguishes filtered ANN recall from access control.
Section 4 qualifies the simplified decoder block, masking and repeatability.
Section 5 describes prompt caching and batch API benefits as conditional.
Section 7 distinguishes expected chance agreement from observed causes
when explaining Cohen's kappa.
Section 8 distinguishes QLoRA from other quantized training methods and
does not promise that paged optimizers prevent every out-of-memory error.
Section 9 distinguishes context from permission isolation, makes unknown
outcomes explicit for retries and notes MCP responses vary by SDK.
Section 10 distinguishes static and dynamic KV caches, latency thresholds,
and overlapping trace spans. Section 11 specifies the convolution formula's
dilation and distinguishes weights from biases. The MiniLM missing-weights
message is now Russian. Capstone links and filtered retrieval requirements
were synchronized with the revised lessons.
All 32 CPU examples and 11 answer checks (44 functions) passed; six
model-backed runs remain unverified without local weights. This is not a claim
that every lesson has received a full pedagogical review.

Sections 0-12 have received a file-by-file beginner review of theory,
code, exercises, answers and transitions. This does not prove that every
explanation is complete or correct; continue to fix concrete findings.
Sections 0-1 have been reviewed; the doctor, diagnosis answer code, math
examples, lesson code and math answer checks ran successfully. The review
corrected the softmax explanation and qualified statistical assumptions.
Section 2 has been reviewed: its three examples, executable lesson blocks
and answer check passed. The metric check now includes unequal FP and FN;
the lessons qualify learning-curve conclusions and independent evaluation.
Section 3 has been reviewed: three examples, executable PyTorch lesson
blocks and the answer check passed. Training diagnostics and clipping
assumptions were clarified; the exercise now checks the training mode.
Section 4 has been reviewed: three CPU examples and the answer check passed.
The lessons qualify causal order information and perplexity; the exercise
check covers nonfinite logits and noninteger sequence length.
Section 5 has been reviewed: two CPU examples, lesson code and answer
check passed. Cost validation rejects nonfinite prices; model generation
remains unverified without the weights.
Section 6 has been reviewed: two CPU examples, the IVF lesson simulation
and answer check passed. IVF exercise handles an empty corpus and rejects
fractional cell IDs. RAG generation and dense retrieval await weights.
Section 7 has been reviewed: three CPU examples, lesson code and answer
check passed. Coverage terminology, paired intervals and interpretation
of position bias were clarified.
Section 8 has been reviewed: two CPU examples and the answer check passed;
the DPO reference-model explanation was qualified. LLM fine-tuning and
QLoRA were not run.
Section 9 has been reviewed: three CPU simulations and the answer check
passed. Independence and the external-effect crash window were clarified;
model-based tool selection still awaits weights.
Section 10 has been reviewed: three CPU examples and the answer check
passed. Cache effects and overlapping trace spans were clarified; the
model benchmark remains unverified.
Section 11 has been reviewed: both CPU examples and the answer check
passed. The field example now explicitly states its row-order assumption.
Section 12 has been reviewed: project requirements and the local service
were read; health, classify and 404 had passed in a local HTTP run.
The review questions qualify sparse bootstrap and filtered ANN recall.
Final CPU review (2026-12-09): local and sibling Markdown links resolve, 130
content Markdown files and 72 Python files pass the repository style check
(<=80 chars, zero `details`, zero em/en dashes), and `git diff --check`
passes. All `task.py` and `solution.py` files use Russian docstrings and
Russian `TODO` messages; exercise checks follow lesson reading order and add
NumPy standardization, causal attention weights, MRR, 4-bit group
quantization, DPO loss, PagedAttention unused slots, and `Conv2d` output size.
New CPU examples cover an OpenAI-compatible HTTP client with retry/usage cost
(`5_llm_applications/02_examples/04_openai_http_client.py`) and a multi-step
agent loop with memory compaction
(`9_agents_and_tools/02_examples/05_agent_loop.py`), and section 11 adds
`03_multimodal_llm_inputs.md`. Current inventory: 65 lessons, 213 self-check
questions + 9 review questions, 32 CPU examples, 6 model-backed examples, 11
exercise blocks (44 functions). Model and GPU paths were not tested without
local weights. Preserve existing worktree changes.
Follow `other/course_review_plan.md` in order, recording each completed
section and its actual checks there and in this file. Do not mark model
experiments as executed without prepared weights.

All new content - lesson prose, code comments in examples, exercise text -
is written in Russian, matching the rest of the repo.

## Universal Line Length Rule (70-80 characters, `.md` AND code)

Same rule as the sibling devops repo: hard-wrap prose at ~70-80 characters
(max 80) with explicit line breaks, not reliance on a renderer's soft-wrap -
applies to lesson `.md` files same as any other text in the repo. Files
touched during the 2026-10-13 restructure are compliant: any line over 80
chars in them is only an allowed exception (a markdown link that can't be
broken mid-URL, or a formula), never unwrapped prose. Untouched pre-existing
files are the real Phase 2 debt and run wider - up to 105 chars seen in
sampled files - treat that as a known gap, not a precedent (as of
2026-10-14 most lesson files are compliant; remaining debt is mainly in
section READMEs, `data/README.md`, `0_lab_setup/` reference pages and dense
example `.py` files).
Allowed exceptions: unbreakable URLs/links, code blocks where wrapping
breaks syntax, tables.

**Phased fix (explicit user decision, recorded here):**
- **Phase 1 (now, ongoing):** every file newly written, or edited for any
  other reason (including a rename/split done for a different purpose, like
  extracting lesson content out of a README.md), must be wrapped at 70-80
  chars as part of that same edit.
- **Phase 2 - done 2026-11-04** at the owner's request: every `.md` was
  reflowed paragraph-by-paragraph (whole paragraph re-wrapped, never a
  single long line cut in two - that leaves orphan words). Remaining lines
  over 80 are only unbreakable links, tables and code. Keep it that way.

## Directory & Structural Conventions

- Top-level sections: `<N>_<name>/` with a sequential integer prefix
  (`0_lab_setup`, `1_math_and_data`, ... `12_capstones`), matching the
  numbering in `.agents/PROJECT_TASK.md`'s "Программа" table and the root
  `README.md`'s "Разделы" list. Keep both in sync with what's on disk.
- Standard leaf template per section: `README.md`, `01_theory/`,
  `02_examples/`, `03_exercises/`, `04_exercises_answers/` - see
  `PROJECT_TASK.md` → "Структура репозитория".
- `README.md` at the section's own root (`N_section/README.md`) is pure
  navigation: intro, reading order of that section's lessons, link to
  labs/exercises, "when to move on" criterion. Do not put lesson content
  there - this file must stay scannable as a table of contents.
- **Lesson files inside `01_theory/` get a numeric reading-order prefix**
  (`01_`, `02_`, ...) matching the section's own README "Порядок чтения" list -
  e.g. `1_math_and_data/01_theory/03_vectors_and_linear_model.md` and
  `05_gradients.md`. Real bug found and fixed
  2026-10-13: every section had 2+ lesson files sitting unprefixed, so their
  alphabetical order on disk (what GitHub/a file browser shows with no
  README open) did NOT match actual reading order - a reader browsing the
  raw directory had zero signal which file to open first. The one exception:
  `12_capstones/01_theory/review_questions.md` stays unprefixed and un-
  numbered on purpose - it is explicitly NOT part of the sequential lesson
  order (see "Consolidated Review Block" below). When adding a new lesson to
  an existing section, insert it at the right position and renumber
  everything after it (both the files and the README's list) rather than
  appending out of order at the end.
  Exception: `1_math_and_data/01_theory/00_rules_and_learning.md` is an
  orientation lesson placed before `01_`; sections 5, 6, 7, 9, 10 got
  new lessons appended at the end (see below).

## README.md Is Navigation-Only, Never Lesson Content

Superseded decision, corrected after checking the sibling devops repo in detail:
`README.md` **never** holds lesson content anywhere in this repo, matching the
devops repo exactly (there, `README.md` only exists at a section's own root and
inside `03_exercises/`, never inside `01_theory/`). Every section used to have
its first lesson living in `01_theory/README.md` - this was fixed: that content
was extracted into a properly named file sitting alongside the section's other
lessons (`0_lab_setup` → `01_theory/01_rules_and_learning.md`, `1_math_and_data`
→ `01_theory/01_vectors_and_linear_model.md`, `2_classical_ml` →
`01_theory/01_classification_basics.md`, `3_neural_networks` →
`01_theory/01_neurons_and_backprop.md`, `4_nlp_and_transformers` →
`01_theory/02_attention.md`, `5_llm_applications` →
`01_theory/01_structured_output.md`, `6_retrieval_and_rag` →
`01_theory/01_rag_basics.md`, `7_evaluation_and_safety` →
`01_theory/01_free_text_evaluation.md`, `8_fine_tuning` →
`01_theory/01_sft_basics.md`, `9_agents_and_tools` →
`01_theory/01_tool_calling.md`, `10_serving_and_operations` →
`01_theory/01_serving_basics.md`, `11_multimodal_and_cv` →
`01_theory/01_convolutions_basics.md`, `12_capstones` →
`01_theory/01_project_workflow.md`), and `01_theory/README.md` was deleted in
every section - there is no index file at that level, same as devops. When
adding a new lesson: it always gets its own descriptively-named file in
`01_theory/`, including the first lesson of a section - never put lesson content
in a file named `README.md`, at any depth.

## Granularity Principle - One Lesson, One Concept-Cluster

`PROJECT_TASK.md` already states this explicitly ("Не пытайся вместить
несколько сложных тем в одну краткую заметку") - this section exists because
an audit found it wasn't being followed uniformly. `PROJECT_TASK.md`'s own
"Программа" table lists, per section, the distinct concepts that section must
cover (comma-separated). Rule of thumb: if that list has more than ~3-4
genuinely distinct concepts for one section, split them across multiple
lesson files instead of one dense file - each split-out lesson still follows
the full 8-step structure (problem → prior-lesson link → explanation →
worked-by-hand example → formula/code → typical mistake → self-check
questions → next step) on its OWN concept-cluster, not a compressed version
of all of them. A single ~100-120 line file trying to cover 6-9 concepts at
once is the failure mode to avoid - it under-serves every concept crammed
into it and structurally can't fit a worked-by-hand example for each one.

## Self-Check Questions - Scale the Block to the Lesson's Density

Every lesson ends with a numbered list of self-check questions under
`## Проверить понимание`, followed by a plain Markdown answer per question:

```markdown
### Разбор вопроса 1

Развёрнутый разбор ответа объясняющим текстом...

```

Do not use HTML `details` or `summary` blocks: lessons must be easy
to read as raw Markdown in an IDE or terminal. Answers remain visible.
Convert old collapsible blocks when editing their lesson; preserve answers
and their correspondence to questions.

**This is a different genre from the devops repo's "Interview Q&A" section**
(bold question + italic `*Ответ:*`, ~10 exam-style questions) - do not import
that format here. This repo's questions are self-check prompts for a learner
mid-lesson, phrased to invite the reader to answer in their own words before
reading the breakdown (see root README "Как читать материал").

That said: **one question per lesson is a floor, not a fixed count.** Scale
the number of answers to how many genuinely distinct ideas the
lesson introduces - a short, single-concept lesson can have one question; a
lesson covering several ideas (even after applying the Granularity Principle
above) should end with a real block of 2-5 self-check questions, each
targeting a different idea from that lesson, not one question covering
everything at once. Place them together under one `## Проверить понимание...`
heading (matching the existing heading style), not scattered through the body.

## Cross-Reference & Validation Discipline

Sections and lessons link to each other and to labs via relative Markdown links
(see the reading order in the root README).

After any structural change (new/renamed/moved lesson, split file, section
reorg), re-verify repo-wide, not just the touched files:

1. **Relative links resolve** - glob `*.md` (excluding `.venv`/`__pycache__`),
   regex `\]\(([^)]+)\)`, skip `http(s)://`/`mailto:`, resolve each with
   `os.path.normpath(os.path.join(dirname, link))`, assert `os.path.exists`.
   Links into sibling repos are NOT relative: use canonical GitHub URLs,
   same as the sibling repos (decided 2026-11-04):
   `https://github.com/krasnosvar/<repo>/tree/main/<dir>/` for directories,
   `.../blob/main/<file>` for files. Relative `../4_python_...` links break
   on GitHub because each repo is published separately. Verify the target
   still exists in the local sibling checkout (strip the URL prefix and
   check the path under `../<repo>/`); numbering drifts there
   independently of this repo.
2. **Fence balance** - `grep -c '^```'` even in every touched `.md`.
3. **Self-check answers** - use ordinary Markdown headings and match every
   question with its answer; do not add collapsible HTML blocks.
4. **No trailing whitespace / stray mixed-script glyphs** - same checks as
   the sibling devops repo: `grep -rnE ' +$'`,
   `grep -nP '[\x{4e00}-\x{9fff}]'`.
5. **Self-reporting hygiene** - the root `README.md` intro states exact
   counts (lessons, examples, exercises, questions). If a structural change
   alters any of these counts (splitting a lesson, adding a self-check
   question block, adding a new review section), update it in the SAME
   change. A stale "78 вопросов" claim after splitting two answers (real
   case, 2026-10-13) is worse than no claim - only assert numbers you can
   back up, and keep calculation vs measurement, syntax-check vs executed
   experiment distinct.

## No Cheat-Sheets (decided 2026-11-04)

Do NOT create `CHEATSHEET.md` cheat-sheets (per section or anywhere else)
in this repo; the earlier per-section cheat-sheets were removed at the
owner's request. Reference material stays in the lessons themselves and in
`other/glossary.md` (the single "term → home lesson" table).

## No Checker/CI/Test Harness - Repo Root Matches the Sibling Repos

On 2026-10-13, at the user's request ("удали чекер и остальное - как в
других репах"), the repo-level tooling was removed: `scripts/check.py`,
`tests/`, `.github/` CI, `Makefile`, `labs.json`, `VALIDATION.md`, and the
shared `coursekit.py` module. Reason: a learner opening the repo root saw a
pile of files with no idea what they were for, and the sibling repos keep
only `README.md`, `.gitignore`, `.agents/`, `other/` at the root. What was
learner-facing was moved, not deleted:
- `scripts/doctor.py` → `0_lab_setup/02_examples/01_doctor.py`;
- `models.json` (pinned model SHAs) → `data/models.json`;
- `PROJECT_TASK.md` → `.agents/PROJECT_TASK.md`;
- `coursekit.py` (paths to `data/` and the model) → inlined into each of the
  10 examples that used it (a `ROOT`, `data()`, `require_model()` block), so
  every example is self-contained and no longer hacks `sys.path`.
Kept at the root on purpose: `pyproject.toml`, `uv.lock`, `.python-version`
(every `uv run` command in the course depends on them), `data/`, `artifacts/`
(local-only, gitignored: model weights and the learner's results).

Consequences for maintenance: do NOT re-add a checker, CI, tests or a
validation report without being asked. Verification is done at edit time by
hand - run the examples you touched (`uv run python <path>`), run
`03_exercises/check.py` (fails with `NotImplementedError`) and
`03_exercises/check.py --answers` (passes) in each touched section, smoke-test
`12_capstones/02_examples/01_ticket_service.py` with curl (health, classify,
404) if you touch it, and run the link, fence and answer checks above. The
per-section `03_exercises/check.py` files are the exercises' own self-check,
not repo tooling - they stay. The `02_examples/`, `03_exercises/` and
`04_exercises_answers/` READMEs stay too: they carry content (run commands +
experiments to try; the exercise statement itself; the solution walkthrough),
unlike the removed `01_theory/README.md` index files.

## Lessons From the Sibling Python Repo's Full Audit (2026-10-13)

A repo-wide beginner-clarity audit of `4_python_my_knowledgebase` found
problems that structural checks (links, numbering, fences) never catch.
They apply here just as much - this repo is a from-zero course too:

- **Every section README answers "зачем"** - what concrete problem the
  section solves and what the reader can do afterwards, not only a reading
  list. A README that is just a topic list made readers ask "why does this
  section exist at all" about a section with perfectly good content.
- **Each prerequisite concept has exactly one home lesson.** If a concept
  (a math notion, a Python construct, an ML term) is used across many
  lessons, find the one lesson that teaches it from zero; every other lesson
  gives a one-line gloss + link there. In the Python repo exceptions,
  `import`, type hints, classes, HTTP and basic SQL were used everywhere but
  taught nowhere - check this repo for the same class of gap (e.g. NumPy
  basics, Python features used in examples, probability terms, tensors).
- **Reordering can move the bug instead of fixing it.** Moving a lesson
  earlier to satisfy one dependency made it use terms that were now defined
  only *after* it. After any reorder, re-audit the lesson that moved earlier.
- **Audit full files, not the first file per section.** A first pass that
  spot-checked one file per section missed an ordering bug that a full read
  found immediately. Parallel read-only forks, one per group of sections,
  each reading every lesson in full, worked well.
- **Run code blocks you add or change - reading is not verification.** Real
  bugs found only by running: a missing import, a framework parameter read
  from the wrong place, an example that didn't demonstrate what the prose
  claimed (a coverage example - fixed and verified with the real tool).
- **General Python prerequisites live in the sibling Python repo.** Link to
  the specific lesson and briefly explain the construct in context if needed.
  AI, math and library concepts must still be explained in this course.
- Check for accidental mixing of Latin and Cyrillic inside words.

- Put optional internals under a normal Markdown heading "Для любопытных".

## What the 2026-10-14 Full Audit Fixed Here (homes to link, not re-explain)

A full read of every lesson + running every script found the same gap class
as in the Python repo: concepts used everywhere, taught nowhere. Each now has
one home - later lessons give a one-line gloss and link there:
- Python topic navigation → `0_lab_setup/python_minimum.md`, diagnostic →
  `0_lab_setup/03_exercises/README.md`;
  general Python explanations belong in the sibling Python repository;
- NumPy shapes/axes, broadcasting, matrix×matrix, standardization, (B,T,D) →
  `1_math_and_data/01_theory/04_arrays_and_axes.md`;
- `exp`/`ln`, sigmoid, `-ln(p)` → `1_math_and_data/01_theory/05_exp_and_log.md`;
- PyTorch basics (tensor, autograd, `nn.Linear`, `nn.Module`, optimizer,
  DataLoader) → `3_neural_networks/01_theory/02_pytorch_basics.md`
  (old 02-04 shifted to 03-05);
- stable softmax (subtract max) →
  `3_neural_networks/01_theory/01_neurons_and_backprop.md`;
- conv output size, kernel/padding/stride, out_channels →
  `11_multimodal_and_cv/01_theory/01_convolutions_basics.md`.
Structure: the over-packed attention lesson was split into
`4_nlp_and_transformers/01_theory/02_attention.md`, `03_transformer_block.md`,
`04_architectures_and_lm_training.md` (lifecycle → `05_`); section 4 examples
renamed to reading order (`01_bpe`, `02_attention`, `03_tiny_transformer`);
every self-check block now answers exactly one question.
Examples fixed because they didn't show what the lesson claimed (found only by
running them): group leakage in `2_classical_ml/02_examples/02_leakage.py`,
deep-tree overfitting in `03_trees.py`, per-epoch loss in
`3_neural_networks/02_examples/02_overfit.py`. Factual fix: "always says
не знаю" has zero false claims and undefined precision (0/0), not "perfect"
precision and not accuracy (7/01; corrected again 2026-10-14). Example and
solution code was rewritten from `;`-joined one-liners into commented blocks -
keep it that way: a from-zero learner reads this code (all
`03_exercises/check.py` files followed on 2026-10-14).
Inventory after the audit (root README): 43 lessons, 119 lesson self-check
questions + 5 review questions, 28 CPU examples verified by running, 6 that
need local weights, 11 exercise blocks.

## What the 2026-10-14 Review Pass Changed (keep consistent)

- **Self-check format:** under `## Проверить понимание...`, use a numbered
  list of questions followed by `### Разбор вопроса N` for each answer in
  the same order. Do not use HTML collapsible blocks. Existing blocks are
  legacy and should be converted when the lesson is edited.
- **Glossary:** the "term → lesson" table lives in `other/glossary.md`
  (linked from root README), not in `other/sources.md`. When a new concept
  gets a home lesson, add a row there.
- New homes: «граф вычислений» →
  `3_neural_networks/01_theory/02_pytorch_basics.md`;
  grounding → `6_retrieval_and_rag/01_theory/01_rag_basics.md`; structured
  output (provider JSON Schema) →
  `5_llm_applications/01_theory/01_structured_output.md`;
  hosted APIs (key in env var, per-token billing, rate limits) →
  `5_llm_applications/01_theory/02_runtime_contract.md`; native function
  calling / `tool` role → `9_agents_and_tools/01_theory/01_tool_calling.md`.
- Section 10 got a new lesson `02_inference_optimizations.md` (vLLM/
  PagedAttention, prefix caching, inference quantization, speculative
  decoding) instead of cramming those into `01_serving_basics.md`
  (Granularity Principle); release/drift renumbered to `03_`. TPOT is
  defined in `01_serving_basics.md`.
- `apply_chat_template(..., return_tensors='pt')` calls whose result is used
  as a tensor pass `return_dict=False` explicitly (default may change in
  future Transformers). `8_fine_tuning/02_examples/02_train_adapter.py`
  was rewritten into functions on 2026-11-05 and follows this rule.
- Capstone timing (one statement everywhere): classifier CPU-baseline after
  section 2, document assistant after 7, classifier model parts after 8,
  diagnostic agent after 9-10.
- Profiles in root README: CPU, MODEL, EMBEDDING, GPU extension.
- Inventory now: 44 lessons, 125 lesson self-check questions + 5 review
  questions; example/exercise counts unchanged.

## What the 2026-11-04 Expansion Added (keep consistent)

Owner asked why the math is needed and to fill 2026 LLM-engineering gaps.
- Math: `00_why_math.md` (concept → where an LLM engineer meets it → what
  breaks); every math lesson ends with `## Где это встретится` (forward
  links); LLM bridges: cosine search (01), standard error of a proportion
  for prompt A/B (03), logits→softmax→temperature→logprobs→perplexity (05);
  optional parts marked «можно вернуться позже» / «Для любопытных».
- New homes: prompt/context engineering → `5/.../03_prompting_and_context`;
  tokens, cost, prompt caching in APIs, batch → `5/.../04_api_tokens_cost_
  caching`; llama.cpp/Ollama/LM Studio → `5/.../05_local_runtimes`; ANN,
  FAISS, pgvector, vector DBs → `6/.../04_vector_stores`; LLM-as-judge
  biases/calibration → `7/.../04_llm_as_judge` (kappa stays in 03); prompt
  injection & guardrails → `7/.../05_guardrails_and_injection`; MCP →
  `9/.../03_mcp` (01_tool_calling keeps a gloss); multi-agent & memory →
  `9/.../04_multi_agent_and_memory`; LLM observability, traces, OTel →
  `10/.../04_llm_observability`. All rows are in `other/glossary.md`.
- New offline examples: `9_agents_and_tools/02_examples/04_mcp_toy.py`,
  `10_serving_and_operations/02_examples/04_trace.py`.
- Facts not re-checked against live docs: default local ports (llama-server
  8080, Ollama 11434, LM Studio 1234, vLLM 8000), "Q4 ≈ 4.5-5 bits/weight".
- Inventory then: 54 lessons, 174 lesson self-check questions + 9 review
  questions, 30 CPU examples, 6 that need local weights, 11 exercise blocks
  with 37 programmable functions (`raise NotImplementedError` in task.py).
- Exercises were extended in sections 1, 5, 6, 7, 9, 10 (14 new functions)
  and capstones got acceptance criteria for cost, prompt versions,
  injection cases, judge calibration, MCP-style boundary, traces; review
  questions 6-9 span the new lessons; competencies matrix has a section
  «Свидетельства в прикладных темах».
- The 3-4 / math 04-05 self-check format leftover was fixed on 2026-11-05.

## What the 2026-11-05 Beginner Rework Changed (keep consistent)

Task: `.agents/BEGINNER_REVIEW_PROMPT.md`, full audit of sections 0-12.
- Root README now starts with who the course is for, required Python,
  concrete outcomes, a short AI/ML/NLP/LLM gloss, the theory → example →
  exercise route, hardware, and when weights are needed (sections 0-4
  need none). Course counts live near the section list.
- `0_lab_setup/python_minimum.md` is navigation only: tables «тема → где
  в курсе → урок Python-базы» (required / can wait). It explains only
  `zip`/`enumerate`, because the Python repo has no lesson on them. The
  diagnostic (`0_lab_setup/03_exercises/`) links each item to its Python
  lesson; learners write in `artifacts/diagnostic.py`.
- AI/ML/NN/NLP/LLM/CV home: `0_lab_setup/01_theory/01_rules_and_learning.md`.
- `1_math_and_data/01_theory/00_why_math.md` now starts from the ticket-
  time task (data, prediction, measurement, error, parameters, MAE,
  variants A/B/C); the LLM «future map» table is at the end, marked
  optional. Lesson 01 opens with a reminder instead of re-introducing ŷ.
- Softmax home moved to `1_math_and_data/01_theory/05_exp_and_log.md`
  (basic softmax on [2, 1, 0]); `2_classical_ml/.../01` only reminds;
  stable softmax stays in `3_neural_networks/.../01`.
- train/validation/test are first named in math 03 (short), taught in
  `2_classical_ml/01_theory/02_model_selection.md`.
- Every `02_examples/README.md` states: after which lesson, idea, input
  data, command, profile, how to read output, what it proves / does not
  prove, one experiment with a prediction (experiments checked by running
  copies). Every `03_exercises/README.md`: lesson, given, task, where to
  write, how to check, meaning of NotImplementedError / ValueError.
  Answers show reasoning and typical mistakes.
- Every lesson self-check uses the numbered list + «Разбор вопроса N».
- Inventory now: 54 lessons, 202 lesson self-check questions + 9 review
  questions, 30 CPU examples, 6 that need local weights, 11 exercise
  blocks with 37 programmable functions.
- Not verified against live docs: MCP `notifications/initialized` and
  -32602 for unknown tool, QLoRA paper numbers (block 64, double quant),
  local runtime ports, «lost in the middle is weaker in newer models»,
  «hidden reasoning tokens billed as output». Model examples were not run
  with weights. Remaining English messages: `MiniLM absent` in
  `6_retrieval_and_rag/02_examples/03_dense_hybrid.py` and English
  `TODO:` texts in most `task.py`.

## Consolidated Review Block

The per-lesson self-check questions above are formative (plain
Markdown questions and answers). A separate cross-topic review block
exists at `12_capstones/01_theory/review_questions.md`: 9 questions, each
deliberately spanning two sections instead of one, for self-test before the
capstone project. Keep it out of the sequential lesson order (it is NOT
"lesson 39") and linked separately from the section's own reading-order list -
see `12_capstones/README.md`'s own separate bullet for the exact pattern.
If another cross-topic review block is ever added elsewhere, follow this
same pattern: own file, explicitly excluded from lesson count, linked
outside the numbered reading order.

## Git & Workspace Discipline

- Treat this repo with the same default caution as any other: confirm scope
  before broad multi-file restructuring (splitting many lessons, renumbering
  sections), the same way plans get confirmed in the sibling devops repo's
  sessions, unless the user has explicitly said otherwise for a given task.
- Never create git worktrees for routine edits here.
- Do not commit without explicit instruction.

## Каталоги tests

Не создавай каталоги с именем `tests` в репозиториях этой серии.
Не удаляй проверки: размещай их рядом с проверяемыми файлами или
в существующих упражнениях и обновляй команды и CI при переносе.

## Длинные тире

Никаких длинных тире (em/en dash) нигде: вместо них обычный дефис "-",
запятая, точка или новое предложение.
