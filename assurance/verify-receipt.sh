#!/usr/bin/env bash
# Owner-side check. Run in a trusted checkout, not as candidate code.
set -euo pipefail
repo=${1:?repository OWNER/REPO}
run=${2:?Actions run ID}
rev=${3:?local proposed release revision}
tree=$(git rev-parse --verify "$rev^{tree}")
meta=$(gh api "repos/$repo/actions/runs/$run")
jq -e '.conclusion == "success" and .path == ".github/workflows/candidate.yml" and (.event == "pull_request" or .event == "merge_group" or .event == "workflow_dispatch")' <<< "$meta" >/dev/null
attempt=$(jq -r .run_attempt <<< "$meta")
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
gh run download "$run" -R "$repo" -n "candidate-receipt-$run-$attempt" -D "$scratch"
jq -e --arg tree "$tree" --arg repo "$repo" --arg run "$run/$attempt" \
  '.repository == $repo and .tree == $tree and .result == "passed" and .run == $run' \
  "$scratch/receipt.json" >/dev/null
printf 'Receipt matches tree %s. This does not approve a deployment or authenticate the reviewer.\n' "$tree"
