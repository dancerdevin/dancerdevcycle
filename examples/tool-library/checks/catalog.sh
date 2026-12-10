#!/bin/sh
set -eu

awk -F, '
    NR == 1 {
        if ($0 != "id,name,status") {
            print "Expected catalog header id,name,status"
            invalid = 1
        }
        next
    }
    {
        if (NF != 3 || $1 !~ /^[a-z0-9]+(-[a-z0-9]+)*$/ ||
            $2 !~ /[^[:space:]]/ || seen[$1]++ ||
            $3 !~ /^(available|on-loan|repair)$/) {
            printf "Invalid catalog row %d: %s\n", NR, $0
            invalid = 1
        }
    }
    END {
        if (NR < 2) {
            print "Expected at least one catalog row"
            invalid = 1
        }
        if (invalid) exit 1
        print "Catalog check passed"
    }
' "${1:?usage: catalog.sh CATALOG_FILE}"
