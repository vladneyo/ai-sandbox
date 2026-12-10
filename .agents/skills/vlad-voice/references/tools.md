# Optional offline tools

Run commands from the skill directory, or resolve script paths relative to it.
Use Python 3.9 or later; no third-party packages or network access are required.
Use these tools only when they help the current task. They do not rewrite text.

## Arithmetic

```bash
python3 scripts/calculate.py '40 * 12' --unit EUR/year --assumption 'price stays fixed'
python3 scripts/calculate.py --unit EUR -- '-2**2'
```

Pass decimal arithmetic with `+`, `-`, `*`, `/`, `**`, unary signs and
parentheses. Use `--` before an expression that starts with a minus sign.
Repeat `--assumption` to record conditions supplied by the caller.

Read the JSON fields: `expression`, `result`, `unit`, `assumptions`, `precision`,
`rounding`, `inexact` and `unit_semantics`. Precision is 28 significant digits;
rounding is `ROUND_HALF_EVEN`. `inexact: true` means arithmetic needed rounding.
Report precision appropriate to the inputs rather than printing every digit.

The unit is an unchecked label. Derive and verify dimensional meaning separately.
The script does not check whether supplied assumptions are true, perform currency
conversion, or make estimates exact. If an input is a range, calculate relevant
bounds and retain the range in the explanation.

Limits: 1,000 expression characters, 128 syntax nodes, integer exponents from
-12 through 12, and nonzero intermediate/result magnitudes from `1e-1000` through
`1e1000`. Names, calls, attributes and other Python constructs are rejected.
The interpreter never uses `eval`. Exit status is `0` for a result and `2` for
an invalid expression or argument; errors are JSON on stderr.

## Explicit response requirements

```bash
python3 scripts/check_response.py --text answer.md --contract assets/response-contract.example.json
```

Use `--text -` to read UTF-8 response text from stdin. Omit `--contract` for
advisory repetition checks only. Adapt the example contract to the actual answer;
its prices and wording are hypothetical examples, not standing requirements.

| Contract key | Meaning |
| --- | --- |
| `required_literals` | Each listed string must occur in the draft |
| `required_alternatives` | At least one string from every group must occur |
| `avoid_phrases` | Report occurrences as advisory warnings |
| `manual_checks` | Carry these questions into the report as pending review |

Use arrays of nonblank strings, and an array of nonempty arrays for alternatives.
Unknown keys and duplicate JSON keys are rejected. Matching case-folds Unicode
and collapses whitespace, then checks substrings. Select qualified phrases,
identifiers or units that genuinely need literal preservation. Translations,
synonyms and reformatted numbers require an appropriate contract or manual review.

Read `literal_status`, `missing_literals`, `missing_alternative_groups`,
`warnings` and `manual_checks_pending`. The tool always reports
`semantic_status: "not_checked"`. A negated phrase can satisfy a literal check;
a numeric string can be part of a larger number. Inspect polarity, scope,
association of numbers with units, confidence and meaning yourself.

Exit `0` means no declared literal requirement is missing, including when none
were declared. Exit `1` means a declared literal requirement is missing. Exit `2`
means malformed input, invalid arguments or an I/O failure. Advisory warnings and
pending manual checks do not change the exit status. Never call this output a
semantic pass, a voice score or proof that all requirements were preserved.

Input limits: 1 MB of response text and 100 KB of contract JSON; up to 100 entries
per field and 20 alternatives per group, with at most 1,000 characters per string.

## Use the results in an explanation

Keep a simple calculation inspectable, for example:

`40 EUR/month × 12 months = 480 EUR/year, assuming the price stays fixed.`

Use a requirement report to repair a concrete omission, then check the revised
meaning. Do not narrate every routine check or run both tools on every response.
When verification is consequential, report its result and its material limit.
