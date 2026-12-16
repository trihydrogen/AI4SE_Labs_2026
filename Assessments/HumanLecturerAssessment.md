# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 3b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: nice choice, also look up CoT and few-shot

## Task 2
- Awarded: 0.5b
- Commentary: visualisation is nice; I appreciate vector format; however, the report should have also contained some words - discussion, interpretation

## Task 3
- Awarded: 0.5b
- Commentary: average query execution time may be a useful metric, e.g. if we wanted LLM to create optimized queries; however, this is again missing some talk around it

## Task 4
- Awarded: 1b
- Commentary: the interpretation is allright, but statistical significance is not dealt with (statistical tests and their interpretation)

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: nice agent explanation in report; I have trouble distincting Evidence from the first description of each requirement - the ones I checked, seemed to be the same information worded slightly differently; nice that the extraction is clearly told not to do merger's work; good that you cap the iterations
- Breakdown:

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

# Week 05 Designing
- Awarded: 0b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0b
- Commentary: nothing submitted

## Task 2
- Awarded: 0b
- Commentary: nothing submitted

## Task 3
- Awarded: 0b
- Commentary: nothing submitted; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: 3b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI commands are the most reasonable option here, so nice

## Task 2
- Awarded: 0.5b
- Commentary: for chunking code files, it would have been more interesting to use AST-based implementation; but since you are using line-based chunking, it is great that the chunks overlap to avoid contextual information loss; you are right to ommit .git, pycache and similar files, but at the same time, you should also permit non-code files (they may add useful context)

## Task 3
- Awarded: 1b
- Commentary: TF-IDF is an okay choice; an embedding model (even if a small non-code one) would have more interesting; same for storage - a vector database would let you try something new

## Task 4
- Awarded: 0.5b
- Commentary: cosine for vector similarity is the default, but usually also the best, so nice

## Task 5
- Awarded: 0.5b
- Commentary: the report summarizes what was done - but what about the results?

## Bonus 1
- Awarded: 0b
- Commentary: nothing submitted

# Week 08 Dissecting
- Awarded: 5b out of 5b
- Commentary: task 1- the right choice for copilot, which suffers from low customisability - the system prompt may unnecessarily clutter your context

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.5b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 0b
