#!/bin/bash
# Exercise the proposed review-service script against a real PostGIS container.
set -euo pipefail

script="$GITHUB_WORKSPACE/openwisp-actions/.github/actions/ci-dependencies/reusable/review_services.sh"
fixture=$(mktemp -d "$RUNNER_TEMP/postgres-review-fixture.XXXXXXXX")
output="$fixture/output"
mkdir -p "$fixture/.github/workflows"
cat >"$fixture/.github/workflows/ci.yml" <<'EOF'
jobs:
  test:
    env:
      AI_REVIEW_SERVICES: postgres
EOF
cat >"$fixture/docker-compose.yml" <<'EOF'
services:
  postgres:
    image: postgis/postgis@sha256:1e85984a7261b01b38a8e7d4166abcdb35370e6b7667a6d6fd9caa057f64eab6
    environment:
      POSTGRES_HOST_AUTH_METHOD: trust
    ports:
      - "127.0.0.1:5432:5432"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -h 127.0.0.1 -U postgres"]
      interval: 2s
      timeout: 5s
      retries: 30
EOF
git -C "$fixture" init -q
git -C "$fixture" add .github/workflows/ci.yml docker-compose.yml
git -C "$fixture" -c user.name=Fixture -c user.email=fixture@example.com commit -qm Fixture
export DEFAULT_SHA
DEFAULT_SHA=$(git -C "$fixture" rev-parse HEAD)
export GITHUB_WORKSPACE="$fixture" GITHUB_OUTPUT="$output"

cleanup() {
  if [ -f "$output" ]; then
    directory=$(sed -n 's/^directory=//p' "$output")
    project=$(sed -n 's/^project=//p' "$output")
    if [ -n "$directory" ] && [ -n "$project" ]; then
      bash "$script" stop "$directory" "$project"
    fi
  fi
}
trap cleanup EXIT

bash "$script" start
directory=$(sed -n 's/^directory=//p' "$output")
project=$(sed -n 's/^project=//p' "$output")
container=$(cd "$directory" && docker compose -p "$project" ps -q postgres)
test -n "$container"
test "$(docker inspect --format '{{.State.Health.Status}}' "$container")" = healthy
python3 -c 'import socket; socket.create_connection(("127.0.0.1", 5432), 5).close()'
