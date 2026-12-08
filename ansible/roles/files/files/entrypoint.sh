#!/bin/sh

set -e

apk add --upgrade --no-cache runuser python3 shadow

groupmod --gid "$PUID" rclone
usermod --uid "$PUID" --gid "$PUID" rclone

cd /srv

exec runuser -u rclone -p -- rclone serve webdav --dir-cache-time 1s --auth-proxy /etc/files/auth-proxy.py --addr 0.0.0.0:8080 --uid "$PUID" --gid "$PUID"
