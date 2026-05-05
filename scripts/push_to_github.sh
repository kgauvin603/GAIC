#!/usr/bin/env bash
set -euo pipefail

OWNER="kgauvin603"
REPO="GAIC"
PROJECT_DIR="/Users/keithgauvin/Projects/GAIC"
ENV_FILE="/Users/keithgauvin/.env"
REMOTE_URL="https://github.com/${OWNER}/${REPO}.git"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"

if [[ ! -f "${ENV_FILE}" ]]; then
  echo "Missing ${ENV_FILE}. Add GITHUB_TOKEN, GH_TOKEN, or GITHUB_PAT to that file." >&2
  exit 1
fi

set -a
# shellcheck disable=SC1090
source "${ENV_FILE}"
set +a

TOKEN="${GITHUB_TOKEN:-${GH_TOKEN:-${GITHUB_PAT:-${PAT:-}}}}"
if [[ -z "${TOKEN}" ]]; then
  echo "No GitHub token found in ${ENV_FILE}. Expected GITHUB_TOKEN, GH_TOKEN, GITHUB_PAT, or PAT." >&2
  exit 1
fi

mkdir -p "$(dirname "${PROJECT_DIR}")"

if [[ "${REPO_ROOT}" != "${PROJECT_DIR}" ]]; then
  if [[ -e "${PROJECT_DIR}" && ! -d "${PROJECT_DIR}/.git" ]]; then
    echo "${PROJECT_DIR} exists but is not a Git repo. Move it aside or choose a clean path." >&2
    exit 1
  fi
  if [[ ! -e "${PROJECT_DIR}" ]]; then
    mkdir -p "${PROJECT_DIR}"
  fi
  rsync -a --delete "${REPO_ROOT}/" "${PROJECT_DIR}/"
  cd "${PROJECT_DIR}"
else
  cd "${REPO_ROOT}"
fi

if [[ ! -d .git ]]; then
  git init
  git checkout -b main
fi

git branch -M main

if git remote get-url origin >/dev/null 2>&1; then
  git remote set-url origin "${REMOTE_URL}"
else
  git remote add origin "${REMOTE_URL}"
fi

if ! git diff --quiet || ! git diff --cached --quiet || [[ -n "$(git status --porcelain)" ]]; then
  git add .
  git commit -m "Prepare GAIC scaffold for GitHub" || true
fi

status="$({ curl -sS -o /tmp/gaic_create_repo_response.json -w "%{http_code}" \
  -H "Accept: application/vnd.github+json" \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  https://api.github.com/user/repos \
  -d "{\"name\":\"${REPO}\",\"private\":false,\"description\":\"GAIC end-state architecture scaffold\"}"; } 2>/tmp/gaic_create_repo_error.log)"

case "${status}" in
  201)
    echo "Created GitHub repo ${REMOTE_URL}"
    ;;
  422)
    echo "GitHub repo may already exist; continuing with push to ${REMOTE_URL}"
    ;;
  *)
    echo "GitHub repo creation returned HTTP ${status}. Response:" >&2
    cat /tmp/gaic_create_repo_response.json >&2 || true
    echo >&2
    echo "Curl error output:" >&2
    cat /tmp/gaic_create_repo_error.log >&2 || true
    exit 1
    ;;
esac

git -c http.extraHeader="Authorization: Bearer ${TOKEN}" push -u origin main

echo "Pushed ${PROJECT_DIR} to ${REMOTE_URL}"
