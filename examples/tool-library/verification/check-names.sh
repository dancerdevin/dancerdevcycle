#!/bin/sh
# A focused producer for the disposable checkout. Put the assertion first.
set -eu
fixture=checks/blank-name.csv
if [ ! -r "$fixture" ]; then
    echo "SETUP missing $fixture" >&2
    exit 2
fi

failed=0
if result=$(sh checks/catalog.sh "$fixture"); then
    echo "FAIL blank-name expected invalid row 2, got success"
    failed=1
else
    status=$?
    if [ "$status" -ne 1 ] || [ "$result" != "Invalid catalog row 2: drill,   ,available" ]; then
        echo "ERROR unexpected catalog result (exit $status) $result" >&2
        exit 2
    fi
    echo "PASS blank-name"
fi

# Each control uses a distinct valid tool ID.
i=1
while [ "$i" -le 64 ]; do
    printf 'id,name,status\ntool-%s,Drill,available\n' "$i" |
        sh checks/catalog.sh /dev/stdin
    echo "PASS control-$i"
    i=$((i + 1))
done
exit "$failed"
