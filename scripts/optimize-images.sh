#!/usr/bin/env bash
# Zet originelen uit images/ om naar WebP in assets/img/ (vereist ImageMagick: brew install imagemagick)
# Gebruik: scripts/optimize-images.sh <bronbestand> <doelbestand.webp> <max-afmeting, bv. 2000x2000>
set -euo pipefail
magick "$1" -auto-orient -resize "${3:-2000x2000}>" -quality 82 "$2"
