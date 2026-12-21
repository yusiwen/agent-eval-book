#!/usr/bin/env bash
# mdbook, from PATH, from the Nix store, or out of the flake's devShell.
# Every other script calls this so a laptop and CI take the same path.
set -euo pipefail

if command -v mdbook >/dev/null 2>&1; then
  exec mdbook "$@"
fi

# An already-installed mdBook in the Nix store. The book needs >= 0.5: book.toml
# uses keys 0.4.x refuses to deserialize.
for candidate in /nix/store/*-mdbook-0.5*/bin/mdbook; do
  if [ -x "$candidate" ]; then
    exec "$candidate" "$@"
  fi
done

FLAKE="."
if [ -f flake.nix ]; then
  FLAKE="path:$PWD"
fi

for candidate in /nix/var/nix/profiles/default/bin/nix "$HOME/.nix-profile/bin/nix"; do
  if [ -x "$candidate" ]; then
    exec "$candidate" --extra-experimental-features 'nix-command flakes' develop "$FLAKE" --command mdbook "$@"
  fi
done

if command -v nix >/dev/null 2>&1; then
  exec nix --extra-experimental-features 'nix-command flakes' develop "$FLAKE" --command mdbook "$@"
fi

cat >&2 <<'MSG'
md.sh: neither mdbook (0.5+) nor nix is available.

  Install mdBook 0.5 or newer, or install Nix so `nix develop` can supply it:

    nix develop --command bash scripts/verify.sh

MSG
exit 127
