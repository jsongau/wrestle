#!/bin/sh
# Print WL_PENDING: wrestler pages on disk that git does not track yet, minus
# the finished slugs passed as arguments. Usage:
#   export WL_PENDING=$(sh build/pending.sh rikishi barry-windham)
cd "${WL_ROOT:-.}"
for d in wrestlers/*/; do
  s=$(basename "$d")
  [ -f "$d/index.html" ] || continue
  git ls-files --error-unmatch "$d/index.html" >/dev/null 2>&1 && continue
  case " $* " in *" $s "*) continue;; esac
  printf "%s," "$s"
done
