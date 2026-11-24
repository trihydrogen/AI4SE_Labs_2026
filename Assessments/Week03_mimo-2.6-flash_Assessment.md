# Assessment by mimo-2.6-flash

# Week 03 Prompting
- Awarded: 3.5b out of 5b
- Commentary: The student delivered a coherent chain of work: three usable prompts (RTF, CRISP, RISEN) carried into a full three-way evaluation with a robust accuracy script, measured inference times and a clean SVG visualization. The main weaknesses are on the analytical side: the Task 3 report contains only raw numbers with no defense of the proposed metric, and the Task 4 report omits any statistical significance test despite it being an explicit requirement. Overall a solid, well-structured submission that falls short of the deeper analysis demanded by Tasks 3 and 4.

## Task 1
- Awarded: 1b   (max 1b)
- Commentary: Three frameworks are chosen (RTF, CRISP, RISEN), correctly avoiding ROSES and zero-shot, each with a cited source (praxislibrary.com) and a justification report covering why it was chosen and what is expected of it. The three prompt files are concrete, well-engineered prompts with an inline schema, strict CSV output contract, anti-hallucination constraints and a fallback for unanswerable questions, and they are genuinely reused as the Task 2 prompts (identical structure evidenced by the prediction outputs).

## Task 2
- Awarded: 1b   (max 1b)
- Commentary: All three prompts were executed over the 155-question dataset, predictions stored per prompt, accuracy computed with a careful result-multiset evaluator, and inference times recorded per prompt. The report identifies the model (gpt-5.6-luna) and each prompt, and the hand-built SVG chart visualizes accuracy, correct counts and inference time with a comparative note (RISEN highest at 27.74%). Deductions are not warranted formally, but note that the report itself is only a list of numbers — the comparison narrative is minimal and the "start a new session per prompt" hint is undocumented; model metadata lives only in the report, not in the data files.

## Task 3
- Awarded: 0.5b   (max 1b)
- Commentary: The metric (SQLite execution time of the generated queries, averaged over 10 runs) is implemented cleanly in evaluate_perf.py and applied to all three Task 2 prediction files, with numeric values reported per prompt — so both required outputs technically exist. However, the task explicitly asks to argue and defend the metric and to discuss whether it complements or replaces the original accuracy metric; the report contains neither, only raw timing figures. Moreover, the metric is a weak proxy for "how well the problem was completed" (sub-millisecond differences dominated by noise, largely independent of query correctness), and this limitation is never acknowledged.

## Task 4
- Awarded: 1b   (max 2b)
- Commentary: The report consolidates accuracy, inference time and SQL execution time into a table, embeds a graph, offers a plausible interpretation of why RISEN's more explicit structure helps with distractor-laden questions, and correctly treats model and coding agent as controlled factors rather than sources of variation. Two significant requirements are missing: no statistical significance test is performed or even attempted (e.g., McNemar on paired correctness; the report only gestures at "limited sample size"), and the analysis is not backed by per-question error inspection. The graph is reused from Task 2 and does not visualize the Task 3 execution-time metric.