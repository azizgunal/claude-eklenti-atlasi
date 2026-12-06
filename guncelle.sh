#!/bin/bash
# Claude Eklenti Atlası — veriyi yeniden topla ve ai.codesla.com'da yayınla.
#   ./guncelle.sh                     veriyi topla + kaydet + yayınla
#   ./guncelle.sh --yalnizca-yayinla  veri toplamadan yalnızca yayınla
set -euo pipefail
cd "$(dirname "$0")"

if [ "${1:-}" != "--yalnizca-yayinla" ]; then
  echo "Veri toplanıyor (birkaç dakika sürer)…"
  GITHUB_TOKEN="$(gh auth token)" python3 -I toplayici/topla.py
fi

git add -A site toplayici docs README.md guncelle.sh .gitignore
if git diff --cached --quiet; then
  echo "Kaydedilecek değişiklik yok."
else
  git commit -q -m "Güncelleme $(date -u +%F)"
fi
git push -q origin main

# site/ klasörünü gh-pages dalına yayınla (GitHub Pages buradan sunar)
git push -q origin "$(git subtree split -q --prefix site main):refs/heads/gh-pages"
echo "Yayınlandı: https://ai.codesla.com (GitHub Pages birkaç dakika içinde günceller)"
