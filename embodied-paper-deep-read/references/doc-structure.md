# Document structure (phase 3)

> Choose one of two content paths. Start from the shared five-chapter outline; adapt the
> sections to the source. Feishu uses native auto-numbering.

## Classify by research focus, not document format

There are exactly two top-level reading categories:

- **模型类（Foundation Model / Model-centric）** — the central research object is a model,
  its capabilities, architecture, training method, or inference behavior. This includes
  foundation models, VLA, world models, and other model or algorithm papers.
- **数据类（Data-centric）** — the central research object is a dataset, data-generation or
  curation pipeline, data governance, or a benchmark and its evaluation protocol. Benchmarks
  are part of this category, not a third category.

“Technical report” and “survey/review” describe document formats, not reading categories.
Either may cover model design, data pipelines, evaluation, robot or system integration, safety,
and deployment in one source. Choose the category that best matches the central claim and
strongest evidence. It sets emphasis; it never removes a material pipeline, model, experiment,
or system result from the note.

Before drafting, make a compact source-wide coverage inventory in `<slug>_evidence.md` and map
each material contribution to a final chapter. Apply the coverage and evidence-detail criteria
in `content-depth.md`. Omit only content that is absent or immaterial; never infer an unreported
stage or parameter.

## Shared five-chapter spine

Use these five functions as the default for both categories. For a short or narrowly focused
source, merge chapters when separate treatment would repeat the same argument (for example,
limitations and conclusions). Preserve the mechanism, evidence, conditions and limits. The
chapter numbers below describe the default outline. In particular, name the technical and evidence chapters
for the technical contribution and evidence actually present, rather than implying an original
method or experiment where there is none.

- **论文基本信息** — required front matter, unnumbered. Immediately below the heading, use a
  native two-column table in Feishu (a pipe table in Markdown), with header `项目 | 信息`.
  One row each for `标题` (original title), `作者`, `机构`, `发布` (venue or arXiv ID and
  publication date), `项目主页` (official project, code and weights links when available),
  and `研读类别` (模型类 or 数据类). Omit the project row when no official resource is known;
  for an unavailable bibliographic fact use `未注明`, never invent it. Keep values short;
  skip review dates and editorial commentary. Put **精华提炼** after the table. A paragraph,
  a list of links, or a heading without the table does not satisfy this requirement.
- **1 研究背景与动机** — define the problem and why it matters; group related methods or
  datasets by role; state the paper's claims and contributions in your own words.
- **2 方法与技术设计** — explain the central model or data contribution and every material
  supporting system, data, training, or evaluation component. Use the category paths below.
- **3 实验结果与证据** — organize by claim or result theme. Cover evidence for the model,
  data resource, benchmark, system, and secondary contributions that the source reports.
- **4 局限性与适用边界** — separate author-stated limitations from evidence-based limitations
  found in this reading; do not attribute the latter to the authors.
- **5 结论与意义** — state what the evidence supports, where the work applies, and how the
  authors' outlook differs from demonstrated results.
- **文末原文来源** — use an arXiv bookmark when available; otherwise link an available DOI,
  publisher, or official source. Do not invent a public link for a local-only PDF.

### 模型类路径

In chapter 2, adapt these generic stage/module subsections to what the source reports (using
concise categorical headings rather than summary sentences; see `writing-style.md`):

- **问题形式化与系统总览** — state the control/modeling formulation, observation-action spaces,
  and overall system boundary when needed to orient a multi-module architecture.
- **模型架构** — explain each material module, its role, and reported inputs, outputs,
  dimensions, conditioning paths, and interfaces.
- **数据构成与预训练** — describe reported sources, human/robot or synthetic mixtures, curation,
  annotation, filtering, and pre-training / supervised fine-tuning objectives and schedules. A
  substantial data pipeline gets dedicated H2/H3 coverage even when the primary category is 模型类.
- **强化学习后训练 / 后训练对齐** — **give post-training or reinforcement learning its own
  standalone H2 subsection whenever it is a substantive contribution** (for example, online or
  offline RL, advantage estimation, policy-gradient / diffusion-step updates, self-imitation,
  residual RL, world-model rollouts, or auto-curriculum). Do not bury a substantive RL or
  post-training stage inside a catchall `训练与推理` section. Fold training and inference together
  only when the paper uses a compact single-stage supervised recipe without separate post-training.
- **部署推理与系统控制** — cover inference schedules, KV/feature caching, control frequency,
  cross-embodiment or compliance interfaces, runtime safety, and hardware integration when
  reported. Do not invent a stage the source does not describe.
- **评测基准与协议** — include a dedicated subsection when the source introduces its own
  benchmark, arena, or evaluation harness alongside the model.

For results, include the decisive model comparisons and ablations, plus material data-quality,
post-training/RL gains, robustness, real-robot/system, latency, safety, or deployment evidence
present in the source.

### 数据类路径

In chapter 2, adapt these subsections to the source:

- **数据目标与来源** — define the target tasks and population, source domains, collection
  conditions, licenses or consent, and intended use when reported.
- **构建与治理流程** — trace reported filtering, deduplication, annotation or synthesis,
  quality control, curation, mixture decisions, versioning, and release. Explain important
  design choices and their effects, rather than listing steps without rationale.
- **数据资产与评测协议** — describe schema, modalities, splits, task definitions, metrics,
  baseline setup, allowed inputs, and leakage or contamination controls as applicable. Include
  model details when needed to interpret baselines or downstream utility.

For results, cover data quality and coverage, benchmark diagnostics, downstream utility,
baseline comparisons, robustness, and failure analysis that the source reports.

### Reports with both kinds of contribution

Choose one of the two categories as the organizing path. Explain each substantial secondary
contribution in chapter 2, with a named subsection when its detail warrants one; discuss its
specific evidence in chapter 3 where the source reports it. For example, a foundation-model
technical report may need full sections on data construction, robot evaluation, and deployment;
a data report may need a detailed account of the models used to establish downstream value.
Do not compress such content into a passing sentence or omit it
because it is not the primary contribution. Allocate detail by technical importance and
evidence, not by paper genre or equal word count.

### Surveys and reviews within either category

Use the same default outline and choose 模型类 or 数据类 by the subject being surveyed.
Do not describe a survey's taxonomy as a newly proposed model, or its cited works as the
survey authors' experiments. Name chapters 2–3 for what the source actually contributes and
what evidence it analyzes; do not force the original-study titles onto a review-only source.
Adapt the internal sections to the evidence:

- **Chapter 1** — the unresolved problem and the survey's own organizing question;
  explain gaps in prior reviews or terminology only when the source identifies them.
- **Chapter 2** — organize the substantive approaches, data resources, pipelines, or evaluation
  designs along the source's own axes. Explain the mechanisms or protocols behind material
  examples and their differences. Give a major axis its own H2/H3 when needed; do not flatten
  several axes into one general-definition paragraph.
- **Chapter 3** — explain what the source's own analysis and the cited studies establish,
  which comparisons share conditions, and where comparison is limited. Attribute cited results
  to the underlying studies and distinguish them from the survey authors' synthesis. A
  landscape or scale table alone is not an experiment ranking.
- **Chapters 4–5** — separate the survey's stated open problems from this reading's assessment,
  then explain which implications the evidence supports.

If the survey has no original training run or common evaluation, say so once where it affects
interpretation; spend the rest of the space on concrete cited mechanisms and evidence.

“核心创新” is not a mandatory subsection. Surface a genuine distinctive idea in its relevant
section or a concise callout; do not manufacture one. If the source lacks a subsection, fold it
in honestly instead of padding.

## Numbering: Feishu-native auto only

**Hard invariant: heading text contains no numeric prefix.** Never hand-type `1`、`1.`、
`1.1`、`1.2.1`、`一、` or `（一）` into an H1/H2/H3 title. A heading that merely looks numbered is
wrong; it must carry Feishu's native `seq` attributes so insertion/deletion re-numbers it:

- Chapter start: `<h1 seq="1" seq-level="auto">研究背景与动机</h1>`
- Continue chapters: `<h1 seq="auto" seq-level="auto">方法</h1>`
- Sub-headings restart per chapter: first H2 in a chapter `seq="1"`, rest `seq="auto"`,
  all with `seq-level="auto"`.
- When an H2 genuinely needs research-line/method-family subsections, start its first H3 with
  `seq="1"` and continue sibling H3 blocks with `seq="auto"`, all with
  `seq-level="auto"`. Do not create H3 for a lone lead-in sentence.
- Front matter (论文基本信息) and the end source section are **unnumbered** — plain
  `<h1>` with no `seq`.

Before publishing, inspect the generated XML: numbered H1/H2/H3 blocks must have both `seq` and
`seq-level="auto"`, and their inner text must begin directly with the title. After publishing,
fetch the outline and representative headings with `--detail full`; reject any numbered title
whose text still begins with a pattern such as `2 方法` or `2.1 网络架构`.

## Chapter separators (Feishu only)

For the Feishu XML version, insert one native `<hr/>` between adjacent numbered H1 chapters.
Do not put separators
inside chapters, between H2/H3 sections, or around the unnumbered front matter and source
section. This is the only decorative divider in the note; use it to mark chapter boundaries,
not to break up ordinary content. Local Markdown keeps its heading-only hierarchy.

For a non-Feishu backend (local md), numbering is literal Markdown `#`/`##` and you may
write "1"、"1.1" as text — see `publishers/local-md.md`. The auto-numbering rule is a
Feishu concern; keep the *structure* identical across backends.
