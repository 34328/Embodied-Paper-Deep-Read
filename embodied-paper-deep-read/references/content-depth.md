# Content depth (phase 3)

> A deep-read must be concrete enough to reconstruct the source's main technical
> argument and its evidential limits.

## Put evidence next to the claim; keep source locations local

In the note, give the baseline, metric, conditions and outcome together. In the local
evidence file, map the claim to its PDF page and relevant section, figure, table or equation.
Never append these navigation markers to the published text, tables, captions or board labels.

Distinguish the authors' reported result or interpretation from this note's own
calculation or assessment. Show the inputs and conditions for a derived comparison.
Omit details the source does not report; do not guess values, fill empty table cells, or
repeatedly list missing fields. Only when a missing detail materially affects understanding
of a central claim, reproducibility, comparison fairness, or applicability, briefly state the
gap where it matters and explain its impact. Do not turn an unknown into a claim of absence.

## Coverage applies across both reading categories

Use the two categories in `doc-structure.md` to choose emphasis, not to decide which reported
technical content may be omitted. A paper or technical report may combine a model, data
pipeline, training recipe, benchmark, real-world system, safety analysis, and deployment
details. Cover each reported area that supports a central claim, affects reproducibility or
interpretation, or determines where the result can be used, even when it is secondary to the
selected category.

While building `<slug>_evidence.md`, keep an internal coverage inventory for the areas present
in the source: model/system design; data sources and processing; training; experiments or
benchmark protocol; real-world/system evaluation; safety, privacy, or deployment; and
limitations/failures. For each material item, capture the steps or mechanism, consequential
choices and parameters, rationale when stated, evidence and outcome, limitations, and page
locators. Map it to a final chapter before drafting. After drafting, compare this inventory
against the actual note: every material item needs a named location and a concrete explanation,
not just an H2 title or one catchall sentence. Reopen the source for any unexplained item.
Do not add empty headings for absent content.

Check the draft in the other direction as well: every central takeaway must trace to a source
entry and a page, figure, or table locator. Identify whether it is the source authors' own
claim or result, a result of a cited study, or this reading's inference. Keep the reported
conditions and limits with the claim. A section that follows source paragraphs in order but
does not clarify the relevant mechanism, protocol, evidence, or distinction and its
significance needs rewriting rather than more translated detail. Apply this check to model
and algorithm papers, data or benchmark work, integrated technical reports, and surveys;
include only elements material to the source, without filling a fixed quota.

Match detail to the source's technical density, not its label as a paper or report. For a dense
report, consider compact tables or process diagrams where they clarify related details; explain
the choices and consequences in prose. For a shorter paper, preserve the same coverage standard
without padding. Summarize repeated or peripheral details, but retain every material technical
claim, condition, caveat, and causal link.

## Surveys: explain the approaches, then synthesize

For a survey or review, the authors' taxonomy and synthesis are its own contributions; the
individual methods, datasets, benchmarks, and results it discusses belong to cited studies.
Identify the major axes of the survey first. For each substantive family in its argument, use
the named representatives needed to explain the mechanism or protocol, the problem they
address, consequential differences, and the evidence for that reading. Do not list every
bibliography entry or substitute a string of names for technical explanation.

Compare families on shared dimensions that matter for the source's research question, using a
compact table when it improves scanning. State the synthesis *after* the comparison: where the
approaches differ, which tradeoff matters, and what cannot be compared because tasks, data,
metrics, or protocols differ. For a benchmark survey, explain what representative tasks,
allowed inputs, and metrics test, and what a score can and cannot establish. Record the survey
page in the evidence file; identify the underlying study by
name when attributing its result.

Do not spend the available detail budget on rephrasing the introduction, repeating definitions,
or listing dataset sizes without their diagnostic purpose. A deep-read should let the reader
reconstruct why a representative approach works, which use conditions the source supports,
and how the evidence limits that conclusion.

## Methods need real dimensions

- For model and algorithm papers, explain each material module's mechanism and role;
  record its **input/output dimension and format when reported**. For a multi-module
  architecture, use a compact interface table when modules share comparable fields; otherwise
  explain them in prose. Include patch features, token dimensions, or head outputs where
  available. Do not
  add placeholders for unreported dimensions; briefly flag a missing dimension only when it
  prevents understanding or reproducing a core module.
- Name concrete hyperparameters when the source gives them: number of blocks, heads,
  hidden dimension, MLP ratio, ViT variant, etc. Separate training-only components
  from the inference path and explain what each design choice changes.

## Trace the architecture before drawing it

After reading the paper, select its matching official configuration. Follow the actual entry
point through preprocessing, module calls and outputs. In the local evidence file, record the
repository revision, config and file/symbol supporting each consequential connection. A README,
checkpoint, demo or inference wrapper alone cannot establish unreleased internals. For partial
releases, draw only verified paths; use a paper figure for the rest. If sources disagree, name
the relevant version and difference; do not merge them into a single execution path.

Start with an overview that a reader can follow from a real input to an output. An existing
paper overview is sufficient when it already does this well. Zoom in only where a mechanism
is still hidden. Draw actual modules and tensors; label arrows with what flows and in which
direction. Show where branches merge and distinguish training from inference. In an attention
detail, identify Q, K/V and which blocks receive the condition. For a cache or a training-only
path, mark creation/reuse or gradient stops when they affect the result. For a central data
pipeline, follow one sample through the transforms into the model. Don't put paragraphs inside
boxes. Check each arrow against the selected implementation and preview at document width.

Use `../assets/architecture-example.svg` as the house style for original method and mechanism
diagrams, enforcing these visual invariants:

- **Fixed column-matched canvas & open whitespace**: Use `width="960"` (height `340–580` fitted
  to content) so the board matches normal reading column width without shrinking fonts; avoid
  `1300px+` canvases. Keep an open `#FFFFFF` canvas (`60%+` whitespace) with **no outer frame
  rectangle and no nested grey multi-panel dashboard boxes**.
- **Strict visual-prose separation (`图文结合`, zero prose inside boxes)**: Inside the diagram,
  place only **2–7 word module names, tensor shapes, short state tags, or a micro numerical
  example** (aim for `<= 75` CJK characters across the board body, excluding the top title and
  legend). **Never put full explanatory sentences, bullet lists, or bottom summary banners inside
  the SVG** — put all causal and mathematical explanations in the surrounding prose.
- **Consistent palette & domain motifs**: Top-left `28px` bold `#193346` title + `18px`
  `#516673` color legend; teal (`#13746C` / `#D5EFE8` / `#92CDBF`) for visual observations or
  latent video frames, ochre (`#925426` / `#F8E3C7`) for actions or control, purple (`#68518B` /
  `#EDE7F6`) for conditions, memory, or advantage signals, and neutral slate (`#516673`) for
  secondary tags. Draw the object that changes: 3-sheet offset stacks (`(-6, +6)` `<rect>`) for
  multi-layer Transformers/generators, stacked frame icons for camera inputs, `5×28` vertical
  strips for action-token chunks, latent frame slabs, 2D piecewise curves, or trajectory
  corridors. Orthogonal `stroke-width="2.4"` arrows connect actual consumers; rows of prose
  boxes or API lifelines cannot substitute for this view.

Keep author figures, ablations and benchmark plots in their original visual form.

## Math / tensor dims: inline only when short

Tensor shapes and math symbols go in **inline LaTeX**, not inline code fences:

- Right: `<latex>\mathbb{R}^{1024 \times H/14 \times W/14}</latex>`
- Wrong: `<code>R^{1024×H/14×W/14}</code>`

This applies to dimensions, formulas, factorization equations (`G = s · T · R · D`),
loss terms, everything mathematical. On a Markdown backend, use `$…$` instead.

Use inline `<latex>` only for short symbols and shapes that belong grammatically inside a
sentence. Put core loss definitions, multi-term objectives, or primary update rules on their own
centered line:

```xml
<p align="center"><latex>\mathcal{L}=\lambda_1\mathcal{L}_1+\lambda_2\mathcal{L}_2</latex></p>
```

- **Simplify notation without losing mathematical meaning**: Strip redundant outer indices (for
  example, quadruple subscripts `g, i, t, k` when group or horizon scope can be stated once in
  prose), outer expectation wrappers when every term shares the same batch distribution, and
  verbose set-builder definitions for simple counts.
- **Avoid display-equation walls**: Keep **1–2 core single-concept display equations per
  subsection** (avoid stacking 4+ standalone display equations in a single H3). Fold trivial
  auxiliary expressions — such as a standard EMA update `m \leftarrow \alpha\mu + (1-\alpha)m`,
  reciprocal match weight `w = 1/K`, or simple scalar clipping bounds — into inline `<latex>` or
  concise explanatory bullets.
- **Pair intricate math with a compact schematic**: When a subsection hinges on multi-step
  denoising transitions, cross-step gradient detachment, leave-one-out memory baselines,
  piecewise compliance curves, or corridor clipping, pair the simplified core equation with a
  minimalist `960px` whiteboard illustrating the geometry or a concrete 1-line numerical case.
- Do not append prose, punctuation-heavy explanations, or coefficient values after a display
  equation on the same line. Move multi-parameter hyperparameter lists into concise bullets or a
  centered table.
- On Markdown use `$$…$$` display math for standalone formulas, not inline `$…$`.

## Training data and data-resource tables

When the source reports model-training composition, use a table when it helps compare several
sources or stages; a simple mixture can be explained in prose. Include the fields that are
reported and material: source/dataset, size or
units, modality or task, mixing ratio, filtering or annotation, purpose/training stage, and
whether it is used for training, validation, or evaluation. Omit unreported fields; do not
calculate ratios from incompatible counts. Briefly explain a missing value only when it changes
how the training composition or a central result should be interpreted.

For a data resource or benchmark, use a table when it makes the source's data inventory clearer.
Select fields supported by the paper, such as source, scale, modality, task, annotation, split,
quality controls, license, and intended use. Explain relationships and design rationale in
prose; do not turn a table into a substitute for describing the pipeline.

- If the paper only does single-stage finetuning, say so honestly ("监督用途") — **do not
  invent** pre-training / post-training stages that aren't there.

## Data pipelines, datasets, and benchmarks wherever they appear

Apply this section whenever the source contains material data governance, a data pipeline, a
dataset, or a benchmark, whether it is the primary contribution or part of a model/system
technical report. Explain the technical decisions that make the contribution work and the
evidence that tests them; use only fields supported by the source.

- For a data pipeline or governance report, trace reported provenance, collection
  and selection rules, annotation or synthesis, deduplication, quality control,
  mixtures, updates, and known coverage or privacy limits. Explain how each
  decision affects the resulting data or downstream task when the report tests it.
- For a dataset or benchmark report, define the tasks and units of evaluation,
  splits, metric computation, allowed inputs, baseline setup, and any leakage or
  contamination controls. Explain what the benchmark measures and what its
  protocol cannot establish. Briefly note an unreported control only when its absence affects
  interpretation of the result.

## System, real-world, safety, and deployment details

When these details are part of the reported contribution or evidence, explain the concrete
setup rather than summarizing it as “validated in the real world.” Include reported robot or
hardware, sensors, control frequency, action interface, runtime components, latency or compute,
operator intervention, task/environment conditions, number of trials, safety constraints, and
deployment failures when available. Separate an illustrative demo from a controlled evaluation;
state what the evidence does and does not establish. Mention an unreported setup detail only
when it materially limits interpretation or reproducibility; record the pages locally.

## Experiment tables: faithful but selective

- Reproduce a complete table only when it is central and reasonably sized. Otherwise keep
  the paper's method, strongest/representative baselines, datasets, metrics, and rows needed
  for the claim. State explicitly which secondary rows or columns were omitted.
- Do not duplicate the same numbers in prose, a recreated table, and a figure. Choose the
  representation that makes the comparison clearest.
- Keep the dataset, metric, evaluation conditions, and baseline identity alongside
  each decisive number. Distinguish absolute differences (percentage points) from
  relative change; do not call a result a win when the table does not show one.
- Highlight the source's method row only when it helps the comparison, and identify
  a best result only where the reported evidence supports it — see `beautify.md`.
