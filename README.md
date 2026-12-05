# TravelPilot AI

TravelPilot AI is a CS4680 project that uses five agent roles across Codex and Claude Code to plan and review a trip. Herdr hosts the terminal sessions. Shared Markdown files carry the assignment, task statuses, deliverables, and review feedback. The [assignment](assignment.md) asks for a five-day Puerto Rico trip for one adult departing Los Angeles, with an all-in budget of $1,200.

## Agent roles

| Role | Tool | Instructions and task | Responsibility |
| --- | --- | --- | --- |
| Coordinator | Codex | [Instructions](agents/coordinator.md) | Translate the assignment into tasks, release dependencies, track reviews, and assemble the final deliverable after approval. |
| Travel Researcher | Claude Code | [Instructions](agents/research.md) · [Task](tasks/research.md) | Investigate destinations, logistics, activities, and alternatives. Record sources and uncertainties. |
| Budget Analyst | Codex | [Instructions](agents/budget.md) · [Task](tasks/budget.md) | Itemize costs, calculate the remaining budget, and flag infeasibility. |
| Itinerary Planner | Claude Code | [Instructions](agents/planner.md) · [Task](tasks/planner.md) | Combine research and budget into a daily schedule and write numbered revisions with change logs. |
| QA Reviewer | Codex | [Instructions](agents/reviewer.md) · [Task](tasks/reviewer.md) | Independently check arithmetic, schedule feasibility, safety, weather alternatives, and evidence. |

## Workflow and revision process

1. The coordinator creates the four task files. Research and budget start at `READY` and can run in parallel. Planning and QA start at `WAITING`.
2. Each worker marks its own task `IN_PROGRESS`, saves the assigned output, then marks the task `DONE`. The coordinator releases planning once both inputs are saved and releases QA once the first itinerary is saved.
3. The first QA review returns `REVISE` with a genuine defect or meaningful improvement and actionable acceptance criteria. The coordinator sets the planner task to `REVISION_REQUESTED` and links the review. The planner writes the next numbered itinerary and records each change.
4. QA checks the revision and returns `APPROVE` or another `REVISE`. Every round is preserved. The coordinator publishes the final Markdown deliverable after QA approval. See the [file protocol](WORKFLOW.md).

## Results

The [final itinerary](output/final.md) covers February 2–6, 2027, with four nights in Old San Juan. The primary estimate is **$1,099 in trip costs plus $101 in contingency**, for a **$1,200 total**. The lower-cost Old San Juan kayak pickup option includes an $8 return ride and estimates $1,085 in trip costs plus $115 in contingency. The [research](output/research.md) and [budget analysis](output/budget.md) are preserved alongside the itineraries.

| Round | Evidence | Outcome |
| --- | --- | --- |
| 1 | [Itinerary v1](output/itinerary_v1.md) · [Review v1](output/review_v1.md) | `REVISE`. QA flagged the reported La Mina closure, airport timing, meal timing, and fallback costs. |
| 2 | [Itinerary v2](output/itinerary_v2.md) · [Review v2](output/review_v2.md) | `REVISE`. The planner revised the schedule and restored the planned reserve. QA identified remaining kayak pickup and cancellation accounting issues. |
| 3 | [Itinerary v3](output/itinerary_v3.md) · [Review v3](output/review_v3.md) | `APPROVE`. QA verified pickup buffers, transfer costs, cancellation examples, and the five-day schedule. |

The [single-agent baseline](baseline/result.md) totals $1,050 plus a $150 contingency. It is easier to scan and retains a larger modeled reserve. The team plan gives more detailed transfer timing, decision thresholds, and priced fallbacks. The [comparison](baseline/comparison.md) applies the repository rubric and explains where each approach falls short.

## Limitations

Airfare, lodging checkout totals, tour availability, pickup terms, and current transit schedules need confirmation for the proposed dates. Research drew on search summaries, and the planner worked from the team's source files. The review verifies the plan against the assignment and stated assumptions. The preserved baseline is a single response with no recorded duration, so the project cannot establish a speed advantage.

## Reproduce the run

1. On macOS, install Herdr, Claude Code, Codex, Bash, and `jq`. Authenticate the coding tools locally. See the [Herdr CLI reference](https://herdr.dev/tui/docs/cli-reference/) and the [course setup walkthrough](https://youtu.be/YslaSfsqJrU).
2. Use a fresh working copy so the recorded task states and outputs stay intact. In that copy, clear the previous run's worker task files, generated outputs, and baseline result before starting. Keep the assignment, agent instructions, workflow, launcher, and baseline prompt.
3. Open a Herdr workspace rooted in the fresh copy and start Codex as coordinator. Instruct it to read `agents/coordinator.md` and `WORKFLOW.md`. Ask it to execute `assignment.md` using the mandatory review loop and create the four task files.
4. From a separate shell pane in the same Herdr workspace, run the launcher. It uses the calling pane to create four worker panes and sends the role startup prompts.

   ```bash
   cd /path/to/TravelPilot-AI
   ./launch_agents.sh
   ```

5. Watch the shared task files and confirm that each worker saves its output before marking the task done. If a worker returns to its prompt and stops polling, resume its monitoring instruction in Herdr, pointing it to its task file. Keep deliverables and revision feedback in the shared files.
6. For the baseline, use a fresh single-agent ChatGPT session with only the [baseline prompt](baseline/prompt.md). Save its response as `baseline/result.md` and compare it with the actual team outputs and reviews. Reproducing the workflow can yield different estimates and findings.

## Submission

Before committing to GitHub, review the staged paths and content for credentials, private information, and local metadata. Record a 1–2 minute demo showing the Herdr panes, roles, handoffs, actual revisions, and baseline comparison. [Course submission form](https://forms.gle/nMHp5owwYidszwt58)
