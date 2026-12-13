# Results

| Setup | Average score |
|---|---:|
| agents-grep | 7.75 |
| agents | 7.25 |
| basic | 6.50 |
| rude | 4.25 |

`agents-grep` scored highest overall, with 10/10 answers on questions 3 and 4. The grep-guided answer to question 4 stood out because it used details from the repository instead of giving a generic response. Its weaker scores on questions 1 and 2 show that this setup was not consistently better. The `agents` setup was close behind and scored more evenly.

The `rude` setup scored lowest at 4.25. Its answers were sometimes detailed, but often missed the point or seemed to add irrelevant or overcomplicated ideas.

## Time and token use

| Setup | Avg. time | Avg. input tokens | Avg. cached tokens | Avg. output tokens |
|---|---:|---:|---:|---:|
| basic (Task 1) | 15.5 sec | ~13.5k | ~7.8k | ~1.5k |
| rude (Task 2) | 32 sec | ~7.3k | ~6.5k | ~2k |
| agents (Task 3) | 14.3 sec | ~13.5k | ~8k | ~1.2k |
| agents-grep (Task 4) | 37.8 sec | ~138.3k | ~118.5k | ~4.3k |

`agents` was the quickest on average, just ahead of `basic`. The rude setup took longer, mainly due to its 76-second answer to question 3. `agents-grep` used far more tokens and took the longest, but got the highest average score.
