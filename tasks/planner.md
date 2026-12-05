Status: DONE
Owner: planner
Dependencies: research DONE with output/research.md and budget DONE with output/budget.md. For revisions, use the latest review identified by the coordinator.
Input: assignment.md, agents/planner.md, WORKFLOW.md, output/research.md, output/budget.md
Output: output/itinerary_v1.md, then output/itinerary_v2.md and higher numbered versions as requested

## Instructions

After READY, synthesize the research and budget into the first itinerary. After REVISION_REQUESTED, apply every item in the specified review and include a change log in the next numbered itinerary. Preserve previous versions.

## Acceptance criteria

- Provide five daily schedules with realistic travel and activity timing, including arrival and departure logistics.
- Itemize and reconcile all costs with the schedule, including contingency. Show the arithmetic against the $1,200 cap and surface any shortfall.
- Include practical safety guidance and weather alternatives. State assumptions, label unverified prices as estimates, and avoid invented bookings or citations.
- On revision, identify how each reviewer item was addressed and recalculate totals affected by changes.

Set this task to IN_PROGRESS for each released round. Save the numbered output before setting DONE.

## Coordinator handoffs

- Released the first itinerary round after the research and budget tasks reached DONE and both output files were present.
- Requested [itinerary v2](../output/itinerary_v2.md) after QA returned REVISE in [review v1](../output/review_v1.md). Address each of the three acceptance criteria in that review and document the changes. Preserve v1.
- Requested [itinerary v3](../output/itinerary_v3.md) after QA returned REVISE in [review v2](../output/review_v2.md). Address both remaining acceptance criteria, covering pickup and check-in logistics and cancellation accounting. Preserve v1 and v2.
