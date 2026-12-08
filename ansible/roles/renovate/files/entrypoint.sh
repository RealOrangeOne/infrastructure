#!/usr/bin/env bash

set -e

curl -fsSL https://github.com/aptible/supercronic/releases/download/v0.2.1/supercronic-linux-amd64 -o ~/supercronic

chmod +x ~/supercronic

# Ever hour (:30) between 08:00 and 23:00
~/supercronic <(echo "30 8-23 * * *" renovate $@)
