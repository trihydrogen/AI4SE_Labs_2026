# Assessment by laguna-s-2.1

# Week 03 Prompting
- Awarded: 4b out of 5b
- Commentary: The submission is well structured and complete for Tasks 1 and 2, with solid prediction outputs, a results report, inference-time measurements, and a visualization. Task 3 delivers a functional execution-time metric implementation and calculated values but omits the required argumentation for why the metric is good/applicable and how it complements or replaces original metrics. Task 4 provides a detailed table, interpretation, and factor discussion but does not perform a statistical significance test as explicitly required, so it receives partial credit.

## Task 1
- Awarded: 1b   (max 1b)
- Commentary: The student chose three distinct prompting frameworks (RTF, CRISP, RISEN) from praxislibrary.com, avoiding the prohibited ROSES and zero-shot approaches. Each framework is implemented as a prompt file (rtf.txt, crisp.txt, risen.txt) that maps cleanly to the natural-language-to-SQL task with a consistent schema, output format, and a {{QUESTIONS}} placeholder. The report explains the rationale for each choice and cites the source URL, satisfying both required outputs (prompt data files and report).

## Task 2
- Awarded: 1b   (max 1b)
- Commentary: Three prediction CSV files (rtf.csv, crisp.csv, risen.csv) cover all 155 input questions with model and prompt identification encoded in the filenames. The report compares the three techniques with accuracy, correct-count, and inference-time figures and references a visualization. Model metadata (gpt-5.6-luna) is included, satisfying the data-with-metadata and brief-comparison-report requirements.

## Task 3
- Awarded: 0.5b   (max 1b)
- Commentary: The student proposed query execution time as an alternative metric and implemented it in evaluate_perf.py, which builds an in-memory SQLite database from the schema/data and measures average total and per-query execution times over 10 runs for each prediction file. Values are computed for all three prompts and presented in the report. However, the report lacks the required argument for why execution time is a good/applicable metric for this problem and does not discuss whether it complements or replaces the accuracy metric from Task 2, leaving a key deliverable incomplete.

## Task 4
- Awarded: 1.5b   (max 2b)
- Commentary: The report consolidates Task 2 and Task 3 metrics into a comparison table and includes a visualization, interpretation of why RISEN outperformed CRISP/RTF, and discussion of the prompt, model, and coding-agent factors. The analysis correctly notes that the accuracy difference is small and subject to limited sample size. However, no statistical significance test (e.g., chi-square or McNemar's test) was performed despite being explicitly required, and the visualization is simply reused from Task 2 rather than presenting new combined metric graphs.
