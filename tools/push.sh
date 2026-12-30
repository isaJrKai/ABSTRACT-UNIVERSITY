#!/bin/sh
# usage: tools/push.sh "message"
python3 tools/build.py && git add -A && ! git grep --cached -q "github_[p]at_" && git commit -qm "$1" && git push -q && echo PUSHED && git log --oneline | head -1
