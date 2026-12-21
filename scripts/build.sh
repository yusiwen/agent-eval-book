#!/usr/bin/env bash
# Build both editions into book/{en,zh}, then write the landing page.
#
# English is the base book.toml; Chinese is the same source tree with the title,
# description, language and src overridden through MDBOOK_BOOK__* (mdBook has no
# --config flag, and two book.toml files would drift). The {{num:key}} markers are
# expanded into a staging copy of each tree first, so mdBook never sees a marker and
# the sources stay the single truth.
set -euo pipefail
cd "$(dirname "$0")/.."

PY="${PYTHON:-python3}"
MD=scripts/md.sh
STAGE=book.staging
BASE="${SITE_BASE:-}"
BUILD_LOG=tmp/build.log
mkdir -p tmp
: > "$BUILD_LOG"

if ! env -u PYTHONPATH "$PY" scripts/expand-numbers.py --quiet >> "$BUILD_LOG" 2>&1; then
  echo "build: expand-numbers failed; see $BUILD_LOG" >&2
  tail -20 "$BUILD_LOG" >&2
  exit 1
fi

env -u PYTHONPATH "$PY" scripts/sync-assets.py --quiet >> "$BUILD_LOG" 2>&1 || true

rm -rf "$STAGE"
mkdir -p "$STAGE"

if ! MDBOOK_BOOK__SRC="tmp/src-en" \
   MDBOOK_OUTPUT__HTML__SITE_URL="$BASE/en/" \
     "$MD" build --dest-dir "$STAGE/en" >> "$BUILD_LOG" 2>&1; then
  echo "build: the en edition failed; last 30 lines of $BUILD_LOG:" >&2
  tail -30 "$BUILD_LOG" >&2
  exit 1
fi

if ! MDBOOK_BOOK__SRC="tmp/src-zh" \
   MDBOOK_BOOK__TITLE="评估即测量：Agent 的测量设计、判据与结论" \
   MDBOOK_BOOK__DESCRIPTION="如何设计一次可信的 Agent 评估：对象、判据、统计与结论" \
   MDBOOK_BOOK__LANGUAGE="zh-CN" \
   MDBOOK_OUTPUT__HTML__SITE_URL="$BASE/zh/" \
     "$MD" build --dest-dir "$STAGE/zh" >> "$BUILD_LOG" 2>&1; then
  echo "build: the zh edition failed; last 30 lines of $BUILD_LOG:" >&2
  tail -30 "$BUILD_LOG" >&2
  exit 1
fi

mkdir -p book
rm -rf book/en book/zh
mv "$STAGE/en" book/en
mv "$STAGE/zh" book/zh
rm -rf "$STAGE"

cat > book/index.html <<'HTML'
<!DOCTYPE html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>评估即测量 · Agent Evaluation as Measurement</title>
<style>
  body { font-family: system-ui, -apple-system, "Segoe UI", "Noto Sans CJK SC", sans-serif;
         max-width: 46rem; margin: 0 auto; padding: 3rem 1.25rem 4rem; line-height: 1.75; }
  h1 { font-size: 1.9rem; margin: 0 0 .25rem; }
  .sub { color: #666; margin: 0 0 2rem; }
  ul.editions { list-style: none; padding: 0; font-size: 1.15rem; }
  ul.editions li { margin: .4rem 0; }
  footer { margin-top: 3rem; padding-top: 1.25rem; border-top: 1px solid #ddd;
           font-size: .875rem; color: #555; }
  code { background: #f4f4f4; padding: .1rem .3rem; border-radius: 3px; }
</style>
<body>
<h1>评估即测量</h1>
<p class="sub">Agent 的测量设计、判据与结论<br>
<em>Agent Evaluation as Measurement: Designing, Grading and Reading an Evaluation You Can Trust</em></p>

<p>分数属于配置，不属于某个变量。一次评估是一次测量设计：对象、单位、预算、判据、统计量，每一样都能把一个真实的差别抹平成一张平表，也能把一张平表说成一句结论。</p>

<ul class="editions">
  <li><a href="en/">English edition</a></li>
  <li><a href="zh/">中文版</a></li>
</ul>

<footer>
<p>书中每个数字都能用仓库里的命令离线复算，不需要模型、不需要密钥、不需要网络。<br>
Every measured number is recomputable offline from the repository — no model, no key, no network.</p>
<p>正文 <a href="https://github.com/yusiwen/agent-eval-book">CC BY-NC-SA 4.0</a>；
脚本与 Lab <a href="https://github.com/yusiwen/agent-eval-book/blob/main/LICENSE">MIT</a>；
实例来自 <code>agent-harness-eval</code>（MIT），钉在 <code>87c4dc8</code>。<br>
Prose CC BY-NC-SA 4.0 · scripts and labs MIT · the running example is <code>agent-harness-eval</code> at <code>87c4dc8</code>.</p>
<p><a href="https://github.com/yusiwen/agent-eval-book">源码与问题追踪 / source and issues</a></p>
</footer>
</body>
HTML

echo "built: book/en (English) and book/zh (中文)"
