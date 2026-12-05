# File-based protocol
All agents share the repository working directory. Coordinator creates one task file per worker. Format:

    Status: READY
    Owner: research
    Dependencies: none
    Input: assignment.md
    Output: output/research.md
    Acceptance criteria: ...

Use WAITING for unmet dependencies, READY for available work, IN_PROGRESS while working, DONE after saving output, REVISION_REQUESTED for revisions. Only coordinator releases dependencies and requests revisions; workers update their own status. Read files directly, never paste deliverables between terminals. Write output before changing status. Preserve numbered revisions and review files. Coordinator may resume polling on CEO request. Workers should periodically check their task while active; if CLI exits or cannot wait, resume with the same role startup instruction. Do not claim a run occurred until actual output exists.
