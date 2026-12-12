#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
out=${1:?Specify an existing writable output directory}
out=$(cd "$out" && pwd)
docker build -t chunwu-cad:bookworm -f "$root/Dockerfile" "$root"
python3 "$root/patent_cad.py" --output "$out"
for src in "$out"/*.scad; do
 name=$(basename "$src" .scad)
 docker run --rm --network none --read-only --tmpfs /tmp:rw,size=128m --cap-drop ALL --security-opt no-new-privileges --memory 768m --cpus 1 --pids-limit 128 --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$out:/work:rw" chunwu-cad:bookworm -o "/work/$name.stl" "/work/$name.scad"
 test -s "$out/$name.stl"
 docker run --rm --network none --read-only --tmpfs /tmp:rw,size=128m --cap-drop ALL --security-opt no-new-privileges --memory 768m --cpus 1 --pids-limit 128 --user "$(id -u):$(id -g)" -e HOME=/tmp -e QT_QPA_PLATFORM=xcb --entrypoint xvfb-run -v "$out:/work:rw" chunwu-cad:bookworm -a openscad --imgsize=1000,700 --autocenter --viewall -o "/work/$name.png" "/work/$name.scad"
 test -s "$out/$name.png"
done
