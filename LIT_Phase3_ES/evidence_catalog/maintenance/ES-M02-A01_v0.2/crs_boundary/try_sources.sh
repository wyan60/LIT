#!/usr/bin/env bash
set -u
target="${1:?private output directory}"
mkdir -p "$target"
for pair in 'https://www.gsi.go.jp/common/000185219.zip TKY2JGD_KANTO.zip' 'https://nlftp.mlit.go.jp/ksj/gml/data/N03/N03-2026/N03-20260101_14_GML.zip N03-20260101_14_GML.zip'; do
 read -r url name <<< "$pair"
 echo "URL: $url"
 if curl --fail --location --connect-timeout 5 --max-time 20 --output "$target/$name.part" "$url"; then
   if unzip -t "$target/$name.part" | tail -1; then
      mv "$target/$name.part" "$target/$name"
      shasum -a 256 "$target/$name"
   fi
 else echo "download unavailable in this workspace"; fi
done
