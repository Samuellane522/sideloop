#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root="$PWD"
mapfile -t ipas < <(find "$root/data/apps" -name app.ipa -type f)
if [[ $# -ge 1 ]]; then ipa="$(realpath "$1")"; elif [[ ${#ipas[@]} -eq 1 ]]; then ipa="${ipas[0]}"; else echo 'Pass the IPA path as the first argument.'; exit 2; fi
umask 077
mkdir -p "$root/data/isidecli"
chmod 700 "$root/data/isidecli"
# Use the locally stored account, never place its password on the command line.
# The user must interact with the terminal for 2FA and any certificate selection.
docker run --rm -it --network host -e USBMUXD_SOCKET_ADDRESS=127.0.0.1:27015 \
  --mount "type=bind,source=$root/data/config.env,target=/run/account.env,readonly" \
  --mount "type=bind,source=$ipa,target=/run/app.ipa,readonly" \
  --mount "type=bind,source=$root/data/isidecli,target=/data/isidecli" \
  --entrypoint /bin/sh sideloop-isidecli:experimental -c 'umask 077; set -a; . /run/account.env; set +a; export ANISETTE_SERVER=https://ani.iloader.app; exec isidecli sideload /run/app.ipa'
