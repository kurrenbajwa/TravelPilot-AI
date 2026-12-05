#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

for dependency in herdr jq claude codex; do
  if ! command -v "$dependency" >/dev/null 2>&1; then
    printf 'Missing required command: %s\n' "$dependency" >&2
    exit 1
  fi
done

if [[ ${HERDR_ENV:-} != 1 || -z ${HERDR_PANE_ID:-} ]]; then
  printf 'Run this script from a shell pane in the existing TravelPilot Herdr workspace.\n' >&2
  exit 1
fi

start_worker() {
  local role="$1" kind="$2" trigger="$3" anchor="$4" direction="$5"
  local split pane
  split=$(herdr pane split "$anchor" --direction "$direction" --cwd "$PWD" --no-focus) || return
  pane=$(jq -er '.result.pane.pane_id' <<< "$split") || return
  herdr agent start "travelpilot-$role" --kind "$kind" --pane "$pane" >&2 || return
  herdr agent prompt "travelpilot-$role" \
    "Read agents/$role.md and WORKFLOW.md. Monitor tasks/$role.md and act when Status is $trigger. Use shared files for all deliverables and handoffs. Save each output before marking the task DONE." >&2 || return
  printf '%s\n' "$pane"
}

research_pane=$(start_worker research claude READY "$HERDR_PANE_ID" right)
start_worker budget codex READY "$research_pane" down >/dev/null
planner_pane=$(start_worker planner claude 'READY or REVISION_REQUESTED' "$HERDR_PANE_ID" down)
start_worker reviewer codex 'READY or REVISION_REQUESTED' "$planner_pane" right >/dev/null

herdr agent list
