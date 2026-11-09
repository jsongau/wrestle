#!/bin/sh
# Print WL_PENDING: wrestlers a research agent is still writing, i.e. any slug
# with an untracked page, module or fact file, minus the finished slugs passed
# as arguments. Catching the module/fact file means a page that appears on disk
# mid-build is already excluded. Usage:
#   export WL_PENDING=$(sh build/pending.sh rikishi barry-windham)
cd "${WL_ROOT:-.}"
{
  git ls-files --others --exclude-standard wrestlers | sed -n 's#^wrestlers/\([^/]*\)/index.html$#\1#p'
  git ls-files --others --exclude-standard build/wldata | sed -n 's#^build/wldata/\(.*\)\.py$#\1#p' | tr '_' '-'
  git ls-files --others --exclude-standard data | sed -n 's#^data/\([^/]*\)\.md$#\1#p'
} | sort -u | while read s; do
  case " $* " in *" $s "*) continue;; esac
  printf "%s," "$s"
done
