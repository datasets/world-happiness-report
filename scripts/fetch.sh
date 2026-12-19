#!/bin/sh
# Download the latest World Happiness Report "Data for Figure 2.1" panel into archive/.
# Its file name changes each report, so read the newest link from the data-sharing page.
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
curl -fsSL -A "$ua" https://worldhappiness.report/data-sharing/ -o archive/data-sharing.html
url=$(grep -o 'https://files.worldhappiness.report/WHR[0-9][0-9]_Data_Figure_2\.1[^"]*\.xlsx' archive/data-sharing.html | sort -u | sort -t R -k2 | tail -1)
[ -n "$url" ] || { echo "Figure 2.1 data link not found" >&2; exit 1; }
rm -f archive/WHR*_Data_Figure_2.1*.xlsx
curl -fsSL -A "$ua" "$url" -o "archive/$(basename "$url")"
echo "$url" > archive/source-url.txt
