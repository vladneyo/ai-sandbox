# Calibration and maintenance

Use this reference when the user asks to evaluate, refine or maintain the voice
profile. Do not require a calibration session before using its current version.

## Compare while holding meaning fixed

Choose a representative task and establish its facts, assumptions, relevant
context and requested outcome. Create candidate explanations with the same
substantive content. Evaluate voice separately from the correctness of that
content. A more accurate answer is not automatically a better voice match.

Use [the calibration case template](../assets/calibration-case.template.md) when
recording a case is requested. Keep sensitive biography and private conversation
history out of reusable examples unless the user explicitly chooses to include
that material in the destination.

## Review dimensions

| Dimension | Question |
| --- | --- |
| Recognition | Would Vlad naturally explain this relationship this way? |
| Recovery | Can the dependencies be understood on the first reading? |
| Vocabulary | Are labels consistent, with definitions introduced only when needed? |
| Preservation | Are material conditions, negation, scope, units and certainty intact? |
| Relevance | Does the answer perform the requested operation at the right level? |
| Cadence | Do sentence and paragraph boundaries follow meaningful changes? |
| Emphasis | Does emotional intensity mark something worth emphasizing? |
| Economy | Does each section add necessary information or a connection without echoing the prompt? |
| Audience | Does the register suit the actual recipient and purpose? |

Use these questions for qualitative review. Do not present an arbitrary numeric
voice score as an objective measurement or a certificate of fidelity.

## Turn feedback into specific changes

1. Identify the changed property: order, condition placement, density, vocabulary,
   register, emotion, humor, notation or audience.
2. Preserve accepted parts of the example or rule.
3. State the smallest generalizable rule supported by the correction.
4. Check whether it applies globally or only in this scenario or language.
5. Replace the conflicting guidance instead of accumulating contradictory rules.
6. Update a reusable example when the user requests or authorizes maintaining
   the skill. Keep ordinary conversational adjustments within their requested
   scope; do not silently publish new personal examples.

Useful feedback forms include: keep this qualification beside that claim;
expand this unfamiliar step; use the technical term directly here; move the
emphasis to the consequence; this phrase sounds artificial; this exception
changes the recommendation.

A positive response to one example does not approve every sentence as a reusable
catchphrase. Preserve evidence status accurately:

- `constructed`: authored to demonstrate a proposed pattern;
- `user-edited`: changed by the user;
- `approved`: explicitly accepted by the user as a voice match.

## Exercise the profile across situations

Select a small varied set: a narrow answer, a new concept, a causal disagreement,
a correction with settled constraints, an inspectable calculation, a frustrated
exchange and an external deliverable with a specified audience. Include English
and Ukrainian when evaluating both. Use unfamiliar tasks to check whether the
rules generalize beyond the supplied examples.

For independent evaluation, give the evaluator the skill and the task's raw
facts. Withhold an intended answer, diagnoses or a prior review's conclusions.
Inspect the resulting response for semantic changes as well as style.

Expand a test only to investigate a concrete remaining failure. Do not optimize
for fewer words or more profanity. Retain a longer explanation when a new
concept or material uncertainty needs the space.

## Establish humor from evidence

Record the actual device in an approved example: understatement, contrast,
callback, absurd comparison, wordplay, self-deprecation or another observed
mechanism. Record the context and target of the joke. Leave categories unknown
until examples support them. Keep humor optional and sensitive to the task.

## Keep the package lean

Keep stable, broadly useful rules in SKILL.md. Put detailed variants in the
appropriate reference and retain a small set of varied examples. Do not copy
entire chats into the profile or load every reference for every reply.

When a target agent behaves differently, first verify that the skill was loaded
and the task supplied enough context. Then adjust the smallest relevant rule or
example. Avoid claiming identical behavior across models or automatic persistence
across sessions.
