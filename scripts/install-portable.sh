#!/usr/bin/env bash
# Offline installation into an existing, user-controlled skill directory.
# Run against a trusted checkout with no concurrent editors or installers.
set -eo pipefail
unset CDPATH GLOBIGNORE
export LC_ALL=C
shopt -s nullglob dotglob
umask 077

fail() {
  printf '[tempo] %s\n' "$1" >&2
  exit 1
}

usage='Usage: bash scripts/install-portable.sh --target EXISTING_SKILLS_DIR [--skill NAME]...'
# Release inventory. A partial checkout must never look like a full install.
catalog=(
  tempo-application-security tempo-assess-codebase tempo-design-architecture tempo-design-verification
  tempo-execute-goal tempo-onboard-project tempo-perform-rca
  tempo-plan-goal tempo-refactor-system tempo-review-change
)
target=''
selected=()
while (( $# )); do
  case "$1" in
    --target)
      [[ -z "$target" && -n "$2" ]] || fail "$usage"
      target=$2 ;;
    --skill)
      [[ "$2" =~ ^tempo-[a-z0-9]+(-[a-z0-9]+)*$ && " ${catalog[*]} " == *" $2 "* ]] || fail "$usage"
      for name in "${selected[@]}"; do
        [[ "$name" != "$2" ]] || fail "Duplicate skill: $2"
      done
      selected+=("$2") ;;
    --help) echo "$usage"; exit 0 ;;
    *) fail "$usage" ;;
  esac
  shift 2
done
[[ -n "$target" && "$target" != *$'\n'* ]] || fail "$usage"

# Check each component before resolving '..' or a trailing slash.
directory() {
  local path=$1 component current=''
  [[ "$path" == /* ]] || path="$(pwd -P)/$path"
  local components=()
  IFS=/ read -r -a components <<<"$path"
  for component in "${components[@]}"; do
    current="$current/$component"
    [[ ! -L "$current" && -d "$current" ]] || fail "Expected real directory: $current"
  done
  cd -P -- "$path" || fail "Cannot enter directory: $path"
  pwd -P
}

source_root=$(directory "$(dirname -- "${BASH_SOURCE[0]}")/../.agents/skills")
target=$(directory "$target")
[[ "$target" != "$source_root" && "$target" != "$source_root/"* ]] || fail 'Cannot install into the skill sources.'
if (( ! ${#selected[@]} )); then
  for entry in "$source_root"/*; do
    [[ " ${catalog[*]} " == *" ${entry##*/} "* ]] || fail "Unexpected package: ${entry##*/}"
  done
  selected=("${catalog[@]}")
fi

# Reject special files and unexpected payloads before any tree comparison.
check_package() {
  local package=$1 item file children links
  [[ ! -L "$package" && -d "$package" && -r "$package" && -x "$package" ]] ||
    fail "Missing or unsafe package: $package"
  for item in "$package"/*; do
    [[ ! -L "$item" ]] || fail "Unexpected link: $item"
    case "${item##*/}" in
      SKILL.md)
        [[ -f "$item" && -s "$item" ]] || fail "Invalid skill: $item" ;;
      agents|references)
        [[ -d "$item" && -r "$item" && -x "$item" ]] || fail "Invalid directory: $item"
        children=("$item"/*)
        (( ${#children[@]} )) || fail "Empty directory: $item"
        for file in "${children[@]}"; do
          [[ ! -L "$file" && -f "$file" && -s "$file" ]] || fail "Invalid asset: $file"
          [[ "$file" == "$package/agents/openai.yaml" ||
             ( "$item" == "$package/references" && "${file##*/}" =~ ^[a-z0-9]+(-[a-z0-9]+)*\.md$ ) ]] ||
            fail "Unexpected asset: $file"
        done ;;
      *) fail "Unexpected asset: $item" ;;
    esac
  done
  [[ -f "$package/SKILL.md" ]] || fail "Missing SKILL.md: $package"
  awk -v name="${package##*/}" '
    { sub(/\r$/, "") }
    NR == 1 { if ($0 != "---") exit 1; next }
    /^---$/ { closed = 1; exit }
    /^name:/ { names++; if ($0 == "name: " name) valid = 1 }
    /^description: [^ ]/ { descriptions++ }
    END { exit !(closed && valid && names == 1 && descriptions == 1) }
  ' "$package/SKILL.md" || fail "Invalid skill header: $package"
  links=$(awk '{
    while (match($0, /\]\([^)]*\)/)) {
      print substr($0, RSTART+2, RLENGTH-3)
      $0 = substr($0, RSTART+RLENGTH)
    }
  }' "$package/SKILL.md")
  while IFS= read -r file; do
    [[ -z "$file" || "$file" == https://* || "$file" == http://* || "$file" == "#"* ]] && continue
    [[ "$file" =~ ^references/[a-z0-9]+(-[a-z0-9]+)*\.md$ && -f "$package/$file" ]] ||
      fail "Invalid skill reference: $file"
  done <<<"$links"
  for file in "$package/references/"*.md; do
    grep -Fq "](references/${file##*/})" "$package/SKILL.md" ||
      fail "Unreferenced asset: $file"
  done
}

pending=()
for name in "${selected[@]}"; do
  check_package "$source_root/$name"
  if [[ -e "$target/$name" || -L "$target/$name" ]]; then
    check_package "$target/$name"
    diff -qr "$source_root/$name" "$target/$name" >/dev/null || fail "Conflict: $name differs"
    echo "[tempo] unchanged $name"
  else
    pending+=("$name")
  fi
done

# mkdir reserves a new name exclusively. Only roll back packages we created.
created=()
rollback() {
  for name in "${created[@]}"; do
    rm -rf -- "$target/$name"
  done
}
trap rollback EXIT
trap 'exit 1' INT TERM HUP
for name in "${pending[@]}"; do
  mkdir "$target/$name"
  created+=("$name")
  cp -RP "$source_root/$name/." "$target/$name/"
  check_package "$target/$name"
  diff -qr "$source_root/$name" "$target/$name" >/dev/null || fail "Incomplete copy: $name"
done
trap - EXIT
for name in "${pending[@]}"; do
  echo "[tempo] installed $name"
done
