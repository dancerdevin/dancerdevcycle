#!/bin/sh
set -eu

if [ "$#" -ne 1 ] || [ -z "$1" ]; then
    printf 'Usage: sh create-fixture.sh NEW_DIRECTORY\n' >&2
    exit 2
fi

fixture_source=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
case "$1" in
    /*) destination=$1 ;;
    *) destination=$PWD/$1 ;;
esac

mkdir -- "$destination"
trap 'printf "Fixture setup failed. Partial checkout left at %s\n" "$destination" >&2' 0
cp -R "$fixture_source/.gitattributes" "$fixture_source/AGENTS.md" \
    "$fixture_source/project-profile.toml" "$fixture_source/checks" \
    "$fixture_source/data" "$fixture_source/docs" "$fixture_source/scenarios" \
    "$destination/"
cd -- "$destination"

# Detach from any Git environment inherited from the calling checkout.
git_local_variables=$(git rev-parse --local-env-vars)
for git_variable in $git_local_variables; do
    unset "$git_variable"
done
export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null
export GIT_AUTHOR_NAME='Tool Library Fixture' GIT_AUTHOR_EMAIL='fixture@example.invalid'
export GIT_COMMITTER_NAME="$GIT_AUTHOR_NAME" GIT_COMMITTER_EMAIL="$GIT_AUTHOR_EMAIL"
export GIT_AUTHOR_DATE='2026-01-05T12:00:00Z'
export GIT_COMMITTER_DATE="$GIT_AUTHOR_DATE"

git init --template= --object-format=sha1 --initial-branch=main --quiet
git add -- .gitattributes AGENTS.md project-profile.toml checks data docs scenarios
git commit --quiet -m 'Seed fictional tool library'

git switch --quiet -c fixture/pr-40
git apply --index "$fixture_source/history/pr-40.patch"
git commit --quiet -m 'Mark inspected safety glasses available'
git switch --quiet main
git merge --quiet --no-ff -m 'Merge fictional PR 40' fixture/pr-40

git switch --quiet -c fixture/pr-42 main
git apply --index "$fixture_source/history/pr-42.patch"
git commit --quiet -m 'Record the cordless drill loan'

git switch --quiet -c fixture/pr-43 main
git apply --index "$fixture_source/history/pr-43.patch"
git commit --quiet -m 'Record the step ladder loan'
git switch --quiet main

trap - 0
printf 'Tool Library fixture created at %s\n' "$destination"
