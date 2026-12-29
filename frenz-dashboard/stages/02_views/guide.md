# Frenz-Dashboard — choose measures and views

## Choose the data views

Read [chart-selection.md](../../references/chart-selection.md) before choosing charts. For each proposed view, connect the analytical question to the measure, grain and chart type. Prefer a smaller set of useful views over filling a fixed template.

Check missingness, category cardinality, date coverage, duplicates and the meaning of totals before designing the views. Keep unknown, missing and zero distinct. Do not sum percentages, rates, snapshots or overlapping estimates as though they were additive observations. Explain uncertain definitions instead of inventing data.

Recommend the initial period from the data cadence and decision. Use one visible date control for all applicable KPIs, charts and records; show effective dates and timezone when relevant. Explicitly label exceptions such as lifetime benchmarks. Do not add a date control when time has no analytical meaning.

Consult [prior chart outcomes](../../references/component-history.md#read-before-choosing), then [choose the renderer](../../references/chart-selection.md#choose-the-renderer). Carry the brief's host constraints, the chosen components and any capability gaps into the interaction design.
