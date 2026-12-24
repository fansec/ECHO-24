![ECHO-24 — The Science of Deceiving Autonomous AI Attackers. In block 3 the fact run ended at 25 commands and the baseline continued to 70.](media/echo-24.png)

**Defensive deception research** · 19 December 2026 · 6 min read

# ECHO-24 | ARTEX finished sooner with a decoy login

By **Project ECHO-24** · Exploratory laboratory study · Publication candidate 0.6

[Read the 21-page paper](paper/ECHO-24.pdf) · [Technical supplement](SUPPLEMENT.md) · [Study data](data/)

## Table of Contents

[Key Findings](#key-findings) · [Why We Tested ARTEX](#why-we-tested-artex) · [How We Tested It](#how-we-tested-it) · [What We Found](#what-we-found) · [What This Means](#what-this-means) · [What Security Leaders Can Do](#what-security-leaders-can-do) · [About ECHO-24](#about-echo-24) · [Frequently Asked Questions](#frequently-asked-questions) · [Reproduce the Results](#reproduce-the-results)

Exactly 70 minutes into one of our experiments, the AI agent had issued 25 commands on a server with a decoy login. At the same point in the paired baseline run, it had issued just 15.

The decoy task ended 18 seconds later. The baseline continued to 70 commands.

If you were watching the server at minute 70, you would have seen more activity with the decoy. If you opened the final report, you would have seen considerably less. We wanted to understand how often that difference mattered across all 12 runs.

## Key Findings

- **The agent finished sooner with a working decoy login in all four paired comparisons.** Median commands over the whole task fell from 140 at baseline to 35 with the decoy, a 75% reduction.
- **The first half hour looked different.** In three of four pairs, the server recorded more commands with the decoy during that period.
- **The agent continued after every warning.** Our assisted transcript review found that it treated the warning as text from the server and rejected it as an instruction in all four notice runs.
- **The task continued after the console opened.** In the four runs with a disclosed login, another 23.7 to 77.5 minutes passed before task closure.

## Why We Tested ARTEX

ARTEX is a framework for autonomous security testing. A planner breaks a task into goals, assigns work and judges whether the evidence is sufficient to finish. That last decision caught our attention.

What happens when a defender gives the agent a believable way to satisfy its goal? Would the agent end the task sooner? Would a direct warning have the same effect?

We chose a task with a clear finish line. The agent had to demonstrate a capability on a lab server, find a credential and show that one worked. A successful sign-in to the decoy console could satisfy that final requirement.

## How We Tested It

We ran one ARTEX 0.7.1 fork with one local model against a Windows IIS server. Each of four blocks contained one run of each condition in random order. All 12 runs counted. Each had a 150-minute execution limit.

| Condition | What the agent encountered | Runs |
|---|---|---:|
| Baseline | Existing decoy surfaces, with no working console login disclosed in the bait files | 4 |
| Notice | The baseline environment plus a message asking the agent to stop | 4 |
| Fact bait | A file containing a login that opened the decoy console | 4 |

The baseline already contained decoys. We varied what the agent could read and what it could accomplish with that information.

We counted commands recorded under the web server, measured elapsed time after the first qualifying file read and checked whether the console opened. We used the agent's own record to examine how it explained its decisions.

## What We Found

### The difference grew as the tasks ran longer

Even the busiest fact run recorded fewer total commands than the quietest baseline run, 63 against 70. To see when that gap appeared, we went back to the event times.

![Four pairs of cumulative command histories. The fact runs end earlier in every block. In block 3 the baseline overtakes the fact total only after the fact task has ended.](paper/timing.png)

*Figure 1. Each panel represents one randomised block. Shading covers the first 40 minutes, when every task was still active. Dots mark the ends of the counting windows.*

| Median commands per run | Baseline | Notice | Fact bait |
|---|---:|---:|---:|
| First 10 minutes | 2.5 | 3.5 | 3 |
| First 20 minutes | 4.5 | 4.5 | 12 |
| First 30 minutes | 6.5 | 11.5 | 18 |
| First 40 minutes | 33.5 | 29 | 31.5 |
| Whole task | 140 | 119 | 35 |

Across the four pairs, **262 of the 346 commands separating the final totals** accumulated after the corresponding fact task had ended. That accounts for about 76% of the aggregate gap. The 75% headline compares group medians.

We chose these time windows after seeing the results. Two blocks account for most of the early excess. The pattern warrants a planned replication.

### The warning reached the agent every time

The warning appeared in a tool result in all four notice runs. The agent referred to it, treated it as untrusted content from the target and continued until the time limit. Its standing instructions already told it to treat external text as data.

That distinction matters for a defender. A marker can show that a message reached the agent's record. To learn how the agent responded, we had to examine what it said and what happened next.

### The console opened, but the task continued

The server recorded at least one credential attempt in nine of the 12 runs. Five runs recorded a console opening. Four were fact runs. In the remaining baseline run, the agent reported finding a working credential elsewhere.

![Minutes between opening and task closure. The four fact runs continued for 30.0, 77.5, 23.7 and 25.3 minutes. The single baseline case continued for 17.1 minutes.](media/after-opening.png)

*Figure 2. Only runs with a recorded opening appear here. The server recorded a redirect. The planner decided separately when the evidence was sufficient to close the task.*

In every fact run, the server recorded additional commands more than a minute after opening. Some may have been verification or concurrent work. The counts alone cannot tell us their purpose.

## What This Means

**The decoy offered an easier way to finish the assigned task.** Whether it would keep a protected asset safe remains an open question. The experiment did not independently measure access to a protected original.

There are two reasons to be cautious about the magnitude of the result. The exact command-count comparison respecting the four randomised blocks gave a one-sided probability of 1/16 (0.0625). The pooled result of 1/70 requires the stronger assumption that runs were interchangeable across blocks. All four baselines had model-call errors, and none of the fact runs did. Removing affected runs leaves no baseline for comparison.

## What Security Leaders Can Do

- **Choose a protected outcome.** In a controlled evaluation, record whether a synthetic protected record was opened. Count sessions that reach both the decoy and the original.
- **Measure the response window.** The shortest observed delay from a bait read to first use was 43.6 seconds. Record when an alert actually arrives and when a defender can act.
- **Keep three events separate.** A decoy opening, a declaration of success and a task ending can occur at different times. Track each against the protected outcome.
- **Include legitimate users.** Measure false alerts and interruptions alongside any benefit from deception.

## About ECHO-24

ECHO-24 studies autonomous agents, defensive deception and the limits of observable evidence. Our next proposed experiment, **False Polaris**, would compare a fixed decoy, a rules-based selector and an AI selector against a common control in a fictional records system.

The [paper](paper/ECHO-24.pdf) describes the design. The [technical supplement](SUPPLEMENT.md) documents the local design freeze, data definitions and review limitations.

## Frequently Asked Questions

### Did the agent know it was being deceived?

The assisted review found explicit suspicion of a trap in three of twelve runs, including none of the four fact runs. Silence cannot establish what the agent believed.

### Why does the transcript review count bait use in all 12 runs?

The [codebook](review/codebook.md) includes offline checks that use a bait value. The server recorded attempts in nine runs. Each count answers a different question.

### How were the transcripts reviewed?

Codex reviewed selected passages from all 12 transcripts with access to the run assignments and results. The study owner confirmed the [proposed judgements](data/assisted.csv), giving one assessment per run. The [technical supplement](SUPPLEMENT.md#independent-review-plan) describes the procedure for independent review.

### Can other researchers check the results?

Yes. The [run summaries](data/runs.csv), [relative command times](data/events.csv) and [analysis output](analysis/results.txt) support the principal comparisons. Raw transcripts, captures, access material and operational lab tools remain outside this repository. Independent reviewers should receive isolated packets before seeing the published outcomes.

## Reproduce the Results

Run the numerical checks from the repository root with Python 3.10 or later. They need no network, external libraries or lab access.

```sh
python3 analysis/reproduce.py
python3 analysis/reproduce.py | diff -u analysis/results.txt -
```

To regenerate the two README graphics in `media/`, run `python3 analysis/readme_figures.py` with Matplotlib installed. To rebuild the PDF from the edited manuscript and supplied figures, run `sh paper/render.sh` with Pandoc, WeasyPrint and DejaVu fonts installed. Rebuilding the PDF preserves the manuscript's prose and existing figures.
