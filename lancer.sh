#!/bin/sh
# Modifie l URL de ton Navidrome
NAVIDROME=http://192.168.1.10:4533
cd "$(dirname "$0")"
python3 serve.py "$NAVIDROME"
