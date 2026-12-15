#!/usr/bin/env bash
# Exporta os 7 slides em PNG 1080x1350 (pronto para o Instagram) em ./export
cd "$(dirname "$0")"
mkdir -p export
for i in 1 2 3 4 5 6 7; do
  google-chrome --headless=new --no-sandbox --hide-scrollbars --force-device-scale-factor=1 \
    --window-size=1080,1350 --virtual-time-budget=8000 \
    --screenshot="export/slide_0$i.png" "file://$PWD/index.html?slide=$i" >/dev/null 2>&1
done
echo "Pronto: $(ls export | wc -l) slides em $PWD/export"
