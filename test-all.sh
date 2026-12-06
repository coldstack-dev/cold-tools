#!/usr/bin/env bash
set -u
cd "$(dirname "$0")"
tools=("$@")
[[ ${#tools[@]} -gt 0 ]] || tools=(root guard cleaner fix verify rewind release box locker)
failed=()
for tool in "${tools[@]}"; do
  case $tool in
    root)
      echo "== root: python3 -m unittest discover -s tests"
      python3 -m unittest discover -s tests || failed+=("root")
      continue
      ;;
    verify) cmd=(python3 scripts/run_tests.py) ;;
    locker) cmd=(python3 -B tools/verify_export.py) ;;
    *) cmd=(python3 -m unittest discover -s tests) ;;
  esac
  echo "== $tool: ${cmd[*]}"
  (cd "$tool" && "${cmd[@]}") || failed+=("$tool")
done
[[ ${#failed[@]} -eq 0 ]] || { echo "failed: ${failed[*]}"; exit 1; }
