#!/usr/bin/env bash
# Run with bash automation/tests/runner.sh. Only a local Git remote is allowed.
set -eu
runner="$(cd "$(dirname "$0")/.." && pwd)/bin/brain-run"
env -i PATH="$PATH" RUNNER="$runner" TMPDIR="${TMPDIR:-/tmp}" \
  GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null GIT_ALLOW_PROTOCOL=file \
  bash --noprofile --norc <<'TEST'
set -euo pipefail
base="$(cd "$TMPDIR" && pwd -P)"
tmp="$(mktemp -d "$base/brain-run-test.XXXXXXXX")"
[[ "$base" == /* && "$tmp" == "$base"/brain-run-test.???????? && ! -L "$tmp" ]] || exit 1
trap 'rm -rf -- "$tmp"' EXIT
export HOME="$tmp" BRAIN_BASE="$tmp/runner" VAULT="$tmp/vault"
mkdir -p "$tmp/bin" "$BRAIN_BASE/prompts"
printf '{{TODAY}}\n' > "$BRAIN_BASE/prompts/demo.md"

cat > "$tmp/bin/codex" <<'STUB'
#!/usr/bin/env bash
set -eu
while [ "$1" != --output-last-message ]; do shift; done
today="$(cat)"
echo "$SCENARIO" > "$VAULT/result.md"
case "$SCENARIO" in
  CRASHED) exit 2 ;;
  FAILED|DEFERRED) echo "$SCENARIO: partial write" > "$2"; exit 0 ;;
  missing) ;;
  *) mkdir -p "$VAULT/_meta/audits"
     echo "demo audit" > "$VAULT/_meta/audits/$today-demo.md" ;;
esac
echo 'OK: stub finished' > "$2"
STUB
chmod +x "$tmp/bin/codex"
export PATH="$tmp/bin:$PATH"
[[ "$(command -v codex)" == "$tmp/bin/codex" && -x "$tmp/bin/codex" ]] || exit 1

git init -q --bare "$tmp/origin.git"
git init -q -b main "$VAULT"
cd "$VAULT"
git config user.name 'Runner Test'
git config user.email 'runner@example.invalid'
git commit -q --allow-empty -m initial
git remote add origin "$tmp/origin.git"
git push -qu origin main
head_id() { git rev-parse HEAD; }
remote_id() { git --git-dir="$tmp/origin.git" rev-parse refs/heads/main; }
initial="$(head_id)"

expect() {
  local want=$1 rc=0 code=0 actual
  export SCENARIO=$2
  case "$want" in FAILED|CRASHED) code=1 ;; esac
  bash "$RUNNER" demo </dev/null || rc=$?
  read -r _ actual _ < "$BRAIN_BASE/state/demo.status"
  echo "$ENGINE / $SCENARIO: $actual (expected $want)"
  [[ "$actual" == "$want" && "$rc" == "$code" ]]
}

export ENGINE=mock AUTO_PUSH=1
echo unfinished > draft.md
expect OK dry
[[ "$(git status --porcelain)" == '?? draft.md' && "$(head_id)" == "$initial" ]]
export ENGINE=codex
expect DEFERRED dirty
[[ ! -e result.md && "$(cat draft.md)" == unfinished ]]
rm draft.md

for outcome in FAILED DEFERRED CRASHED missing; do
  if [[ "$outcome" == missing ]]; then expect FAILED missing; else expect "$outcome" "$outcome"; fi
  [[ "$(cat result.md)" == "$outcome" && "$(git status --porcelain)" == '?? result.md' ]]
  [[ "$(head_id)" == "$initial" && "$(remote_id)" == "$initial" ]]
  rm result.md
done

unset AUTO_PUSH
expect OK local
[[ "$(head_id)" != "$initial" && "$(remote_id)" == "$initial" && -z "$(git status --porcelain)" ]]
export AUTO_PUSH=1
expect FAILED unsynced
[[ "$(remote_id)" == "$initial" && "$(git status --porcelain)" == ' M result.md' ]]
git restore -- result.md
git push -q origin main
before="$(head_id)"
expect OK publish
[[ "$(head_id)" != "$before" && "$(remote_id)" == "$(head_id)" && -z "$(git status --porcelain)" ]]
echo 'Runner tests passed.'
TEST
