#!/usr/bin/env bash
# Local preview of the site, using the same Jekyll/plugins as GitHub Pages.
# Requires Docker. Usage:  scripts/serve.sh        → http://localhost:4000
#                          scripts/serve.sh build  → one-off build into _site/
set -euo pipefail
cd "$(dirname "$0")/.."
docker volume create etienneweb-bundle >/dev/null
# The gem cache volume must be writable by the current user.
docker run --rm -v etienneweb-bundle:/bundle ruby:3.3 chown -R "$(id -u):$(id -g)" /bundle
mkdir -p _site .jekyll-cache
RUN=(docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e BUNDLE_PATH=/bundle
     -v etienneweb-bundle:/bundle -v "$PWD":/site -w /site)
if [[ "${1:-serve}" == "build" ]]; then
  "${RUN[@]}" ruby:3.3 sh -c "bundle install --quiet && bundle exec jekyll build --strict_front_matter"
else
  TTY=(); [[ -t 0 ]] && TTY=(-it)
  "${RUN[@]}" "${TTY[@]}" --name etienneweb-preview -p 127.0.0.1:4000:4000 -p 127.0.0.1:35729:35729 ruby:3.3 sh -c \
    "bundle install --quiet && bundle exec jekyll serve --host 0.0.0.0 --livereload --force_polling"
fi
