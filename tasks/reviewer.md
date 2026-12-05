Status: DONE
Owner: reviewer
Dependencies: planner DONE with the itinerary version identified for review. First round uses output/itinerary_v1.md.
Input: assignment.md, agents/reviewer.md, WORKFLOW.md, output/research.md, output/budget.md, the itinerary under review, and prior reviews when applicable
Output: output/review_v1.md, then output/review_v2.md and higher numbered reviews as requested

## Instructions

After READY or REVISION_REQUESTED, independently evaluate the specified itinerary. For the first review, return REVISE with at least one genuine defect or meaningful enhancement. Give actionable acceptance criteria grounded in the itinerary and its evidence. For subsequent reviews, verify each requested change and check for regressions. Return APPROVE only when all issues are resolved, otherwise return REVISE with the remaining items.

## Acceptance criteria

- Independently recalculate costs and check that the plan covers each category, includes contingency, and satisfies the $1,200 cap.
- Check all five days for feasible timing, safety, weather alternatives, clear assumptions, and transparent sourcing and price labels.
- Record the verdict, reviewed version, and concrete findings in the numbered review. Preserve earlier reviews.

Set this task to IN_PROGRESS for each released round. Save the numbered review before setting DONE.

## Coordinator handoffs

- Released independent review of [itinerary v1](../output/itinerary_v1.md) after the planner marked the first round DONE. Save the decision in [review v1](../output/review_v1.md).
- Released independent review of [itinerary v2](../output/itinerary_v2.md) after the planner marked the revision DONE. Check each item in [review v1](../output/review_v1.md) and save the verdict in [review v2](../output/review_v2.md).
- Released independent review of [itinerary v3](../output/itinerary_v3.md) after the planner marked the revision DONE. Check both items in [review v2](../output/review_v2.md) and check for regressions. Save the verdict in [review v3](../output/review_v3.md).
