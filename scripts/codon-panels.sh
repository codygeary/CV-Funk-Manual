#!/bin/zsh
# Codon's panels for its manual, light and dark, with VCV Rack's screenshot mode (after capture-panels.sh, for the
# Codon plugin alone and into its own folder, so the other captures are left as they are). Quit Rack first.
#   scripts/codon-panels.sh        then: python3 scripts/codon-panels.py (the screen in, the web images)
# Rack runs against throwaway user folders holding only the installed CVfunkCodon plugin; renders land in
# panel-captures/codon-panels/{light,dark}/CVfunkCodon (git-ignored).
set -e
APP="/Applications/VCV Rack 2 Free.app/Contents"
PLUGINS="$HOME/Library/Application Support/Rack2/plugins-mac-arm64"
ROOT="${0:A:h:h}"
WORK="$ROOT/panel-captures/codon-panels"
ZOOM=4   # (4: sharp enough for the landing page's hero images; the panel page's images are scaled down from it)
if pgrep -xq Rack; then echo "Quit VCV Rack first."; exit 1; fi
darken() { find "$@" -name "*-dark.svg" | while read f; do cp "$f" "${f%-dark.svg}.svg"; done }
rm -rf "$WORK"; mkdir -p "$WORK"
for theme in light dark; do
  U="$WORK/user-$theme"
  mkdir -p "$U/plugins-mac-arm64"
  cp -R "$PLUGINS/CVfunkCodon" "$U/plugins-mac-arm64/"
  args=(-u "$U" -t $ZOOM)
  if [[ $theme == dark ]]; then
    SYS="$WORK/system-dark"
    cp -R "$APP/Resources" "$SYS"
    ln -sf "$APP/Resources/libRack.dylib" "$SYS/libRack.dylib"
    darken "$SYS/res" "$U/plugins-mac-arm64"
    cp "$SYS/res/ComponentLibrary/ScrewBlack.svg" "$SYS/res/ComponentLibrary/ScrewSilver.svg"
    echo '{"preferDarkPanels": true}' > "$U/settings.json"
    args=(-s "$SYS" $args)
  else
    echo '{"preferDarkPanels": false}' > "$U/settings.json"
  fi
  echo "Rendering $theme panels..."
  "$APP/MacOS/Rack" $args > /dev/null 2>&1 || true
  cp "$U/log.txt" "$WORK/rack-$theme.log" 2>/dev/null || true
  mv "$U/screenshots" "$WORK/$theme"
  rm -rf "$U" "$WORK/system-dark"
done
for theme in light dark; do rm -rf "$WORK/$theme/Core" "$WORK/$theme/Fundamental"; done
echo "Done: $(find "$WORK" -name '*.png' | wc -l | tr -d ' ') panels in $WORK"
