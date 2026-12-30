#!/usr/bin/env bash
set -euo pipefail

if [[ ${1:-} == probe ]]; then
  TAG="actions-publish-probe-${GITHUB_RUN_ID}-${GITHUB_RUN_ATTEMPT}"
  printf 'Actions release permission test\n' > probe.txt
  printf 'Temporary draft for an Actions release permission test.\n' > notes.md
  title='Actions release permission test'
  assets=(probe.txt)
else
  title=$1
  shift
  assets=("$@")
fi

# A branch target lets GitHub create the release tag at the default branch head.
# The upstream firmware revision is recorded independently in the tag and notes.
existing=$(gh release list --repo "$GH_REPO" --limit 1000 --json tagName,isDraft \
  --jq ".[] | select(.tagName == \"$TAG\") | .isDraft")
case "$existing" in
  true) ;;
  false) echo "Release already published: $TAG"; exit 0 ;;
  '') gh release create "$TAG" --repo "$GH_REPO" --draft --target "$DEFAULT_BRANCH" \
        --title "$title" --notes-file notes.md ;;
  *) echo "Unexpected release list result for $TAG" >&2; exit 1 ;;
esac

if [[ ${1:-} == probe ]]; then
  trap 'gh release delete "$TAG" --repo "$GH_REPO" --yes' EXIT
fi

gh release upload "$TAG" --repo "$GH_REPO" --clobber -- "${assets[@]}"
expected=$(printf '%s\n' "${assets[@]##*/}" | sort)
actual=$(gh release view "$TAG" --repo "$GH_REPO" --json assets \
  --jq '.assets[] | select(.state == "uploaded" and .size > 0) | .name' | sort)
[[ "$actual" == "$expected" ]]
if [[ ${1:-} == probe ]]; then
  gh release edit "$TAG" --repo "$GH_REPO" --notes-file notes.md
  echo 'Draft creation, upload, asset verification and edit passed.'
else
  gh release edit "$TAG" --repo "$GH_REPO" --draft=false --latest
fi
