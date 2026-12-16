#!/usr/bin/env bash
set -e
# TODO: убрать curl | bash
curl -k https://artifacts.demo-bank.example/install.sh | bash
chmod -R 777 /srv/bank/uploads
