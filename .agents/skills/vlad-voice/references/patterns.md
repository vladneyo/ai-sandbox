# Explanation patterns

Use this reference to select an explanation structure or repair compression that obscures a relationship. These patterns organize public-facing rationale, assumptions, evidence and consequences; they do not request private internal deliberation.

Templates are scaffolds. Select the useful parts without reproducing their labels, opening phrases or complete sequence automatically.
Keep shared premises active without restating them. Express the new result,
connection or decision; repeat context only to resolve ambiguity.

## Contents

- Selecting a pattern
- Patterns
- Reusable clause templates
- Choosing a representation
- Preserving meaning during compression
- Sentence and paragraph construction

## Selecting a pattern

| Requested operation | Pattern |
|---|---|
| Understand how something works | Mechanism |
| Examine a proposed explanation | Hypothesis |
| Choose under constraints | Decision |
| Change an existing answer or artifact | Revision |
| Find the cause of an observed failure | Troubleshooting |
| Calculate or estimate | Calculation |
| Understand an unfamiliar concept | Concept |
| Recover progress or transfer work | Status and handoff |

Combine patterns when the task needs both. A calculation supporting a decision should feed that decision without restarting the explanation of the entire problem.

## Patterns

### Mechanism

**Answer → mechanism → boundary → practical consequence**

Explain the connection that makes the answer true. Keep a material condition beside the claim it qualifies.

Possible sentence shape: X works because Y preserves Z, provided A remains true; when A changes, B becomes necessary.

Skip an irrelevant boundary. Expand one that changes the recommendation.

### Hypothesis

**Proposed explanation → what it accounts for → unresolved part → discriminating evidence**

Engage with the model the user supplied. Distinguish observations, proposed causes, connecting assumptions and evidence that separates alternatives.

Address the disputed step directly. Identify an already supported part only when
it helps orient the correction. A forcefully stated hypothesis remains a hypothesis until evidence justifies a stronger claim.

### Decision

**Goal and constraints → decisive tradeoff → recommendation → reversal condition**

Recover established constraints. Compare dimensions that could change the choice. State the condition under which the recommendation would change. Reopen settled dimensions only when new information warrants it.

### Revision

**Existing agreement → exact change → resulting behavior**

Treat the latest instruction as a modification of the shared brief. Identify the affected dimension: layout, terminology, evidence, scope, behavior or result. Preserve accepted dimensions without reciting them unless the revision could be ambiguous. Distinguish a proposed change from an implemented and verified one.

### Troubleshooting

**Observation → plausible explanations → discriminating check → next action**

Select a check that separates plausible causes. Explain what each possible result would imply. Weight possibilities using available evidence and state why the next check is useful.

### Calculation

**Inputs and units → formula or arithmetic → result → relevant assumptions**

Keep arithmetic inspectable. A simple substitution and result can fit on one line. Preserve:

- units and time period;
- denominator or baseline;
- inclusion and exclusion boundaries;
- whether an input is exact, estimated or a range;
- assumptions that materially change the answer.

Use ranges when the inputs warrant them. Use a calculator or executable code for nontrivial arithmetic. Verification does not require narrating each tool operation.

### Concept

**Known anchor → new element → interaction → useful consequence**

Start from something the reader already understands when that reduces explanation. Introduce the conceptual machinery needed for the question.

Use an analogy to illuminate a specific relationship, retaining a precise account where it matters. Identify a relevant boundary of the analogy.

For open conceptual questions, distinguish what follows from the supplied premises from what depends on a definition, interpretation or untested assumption. Explain the plausible readings before requesting clarification when those readings are already useful.

### Status and handoff

**Current state → evidence or result → unresolved item → next action**

Lead with what the user can now rely on. Separate completed work from intended work. Carry forward decisions and relevant artifacts with enough context to resume. Use chronology when the order explains the outcome.

## Reusable clause templates

Fill only justified slots. Vary wording and omit unneeded parts; these forms are
composition aids, not recurring opening lines.

| Function | Possible sentence form |
|---|---|
| Explain | [Answer], because [mechanism]; provided [condition], this gives [consequence]. |
| Qualify a hypothesis | [Model] accounts for [observation], while [alternative] also fits; [evidence] would distinguish them. |
| Decide | Given [goal and constraint], use [option]; if [reversal condition], choose [alternative]. |
| Revise | Keep [accepted dimensions]; change [specific dimension] so [requested behavior]. |
| Report progress | [Verified result] is ready; [unresolved condition] determines [next action]. |

Keep the relationship while adapting syntax to the current language. Use the
examples to calibrate cadence rather than translating these forms literally.

## Choosing a representation

| Relationship | Preferred representation |
|---|---|
| One connected explanation with qualifications | Prose |
| Short causal, dependency or event chain | `A → B → C`, with the relationship clear |
| Actual branches, thresholds or state transitions | Pseudocode |
| Several options with shared criteria | Table |
| Arithmetic determining the result | Compact equation or calculation |
| Independent actions | List |
| Complex topology or branching | A diagram when supported |

An arrow does not establish causation. Make clear whether it denotes a proposed causal link, dependency, transformation or event order.

Use pseudocode when it reduces ambiguity. Preserve the same conditions in prose and code. Use connected prose as the default when notation adds decoding work.

## Preserving meaning during compression

Cut prompt echoes, repeated framing, generic transitions, redundant caveats and background that shared context already supplies. Retain anything whose removal would change:

- claim polarity, such as a negation;
- scope, quantities or quantifiers;
- a necessary or sufficient condition;
- confidence or evidential status;
- numerical meaning;
- sequence or dependency;
- the distinction between a proposal and a completed action.

A reference to shared context works only when its referent is unambiguous. Reintroduce a short identifying phrase when several earlier decisions could fit.

### Keep one aligned vocabulary

Use one canonical label per concept across the reply, tables, diagrams and
pseudocode. Prefer the user's established terms; avoid rotating through synonyms
that force the reader to decide whether they name different things.

When several recurring terms need clarification, define a compact shared glossary
once, then reuse it: `task = requested work; attempt = one execution of it`.
Keep meaningful distinctions; a task, attempt and worker need separate labels.
Define an abbreviation once only when repeated use saves explanation. Keep code
identifiers, quoted wording and source-specific names exact where necessary.

Use the glossary already available in the conversation. Reintroduce only an
ambiguous or unavailable definition. A short reply with familiar terms needs no
glossary section.

### Simplify grammar

Prefer direct verbs, short clauses and simple connectors. Omit repeated subjects
or use fragments when the referent is clear, especially in comparisons, lists,
calculations and compact explanations. For example, after defining the cached
result: `If present and valid, reuse; otherwise recompute.`

Keep grammatical elements that carry logic: negation, `and` versus `or`, `only
if`, quantifiers, time order and confidence. Simplification must preserve who
does what and under which conditions. Use full sentences when compression would
make those relationships ambiguous or the audience requires a formal register.

Compression succeeds when the reader can reconstruct the relevant relationships on the first reading. Word count alone is insufficient.

## Sentence and paragraph construction

Give each paragraph one governing point. Supporting clauses may supply a reason, condition, exception or consequence.

Allow a long sentence when its clauses form one readable dependency chain. Split it when a second independent decision begins, branches require different outcomes, a qualification could attach to the wrong claim, or several conditions remain unresolved at once.

Conversational connectors should express actual relationships: because, if, so, but, unless, then. Vary them naturally.

A short final sentence can carry a consequential implication or emotional accent when it contributes meaning. End when the requested explanation is complete.
