# Sourced only by Tempo maintainer entry points running from the checkout root.
# Nested package scripts also invoke pnpm, so a single corepack call is insufficient.
if ! command -v pnpm >/dev/null 2>&1; then
  if ! command -v corepack >/dev/null 2>&1; then
    echo "[tempo] Install pnpm 9 (npm install -g pnpm@9) and rerun ./bootstrap." >&2
    exit 1
  fi
  # Use the version pinned in this checkout without changing global Corepack settings.
  shim_dir="$(mktemp -d)"
  trap 'rm -f -- "$shim_dir/pnpm" "$shim_dir/pnpx"; rmdir -- "$shim_dir"' EXIT
  corepack enable --install-directory "$shim_dir" pnpm
  export PATH="$shim_dir:$PATH"
fi

