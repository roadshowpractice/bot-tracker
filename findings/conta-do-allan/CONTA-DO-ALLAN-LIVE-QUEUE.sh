#!/usr/bin/env bash
# CPU-gated live profile checks for Conta do Allan current variants.
# Queued 2026-12-19 at Justin's direction. Light checks only:
# public existence check + profile_history with 3 scroll rounds per variant.
# Waits while load1 >= 2.0 or a whisper transcription is running.
set -u
cd "$HOME/repos/dl_wm" || exit 1
OUT="$HOME/repos/dl_wm/outputs/conta_do_allan_live_2026-12-19"
LOG="$HOME/Desktop/CONTA-DO-ALLAN-LIVE-QUEUE.log"
SUMMARY="$HOME/Desktop/CONTA-DO-ALLAN-LIVE-2026-12-19.md"
export PATH="$HOME/micromamba/envs/dl_wm/bin:$PATH"
mkdir -p "$OUT"
VARIANTS="47contadoallan 48contadoallan 52contadoallan 53contadoallan _revistatimeline revistatimeline.tv allanconta45"

gate() {
  local waited=0
  while true; do
    load=$(awk '{print $1}' /proc/loadavg)
    busy=$(pgrep -fc "transcribe_media_faster_whisper" || true)
    ok=$(awk -v l="$load" 'BEGIN{print (l < 2.0) ? 1 : 0}')
    if [ "$ok" = "1" ] && [ "${busy:-0}" = "0" ]; then
      echo "$(date '+%F %T') gate open: load1=$load whisper=$busy" >> "$LOG"
      return 0
    fi
    if [ "$waited" -ge 21600 ]; then
      echo "$(date '+%F %T') gate timeout after 6h: load1=$load whisper=$busy" >> "$LOG"
      return 1
    fi
    echo "$(date '+%F %T') waiting: load1=$load whisper=$busy" >> "$LOG"
    sleep 60
    waited=$((waited + 60))
  done
}

echo "$(date '+%F %T') QUEUE START variants: $VARIANTS" >> "$LOG"
{
  echo "# Conta do Allan — live profile checks, 2026-12-19"
  echo
  echo "CPU-gated queue. Light checks: public existence + profile_history, 3 scroll rounds."
  echo "A failed capture is a failed capture, not a finding. Unavailable to this"
  echo "viewpoint is not proof of deletion."
  echo
} > "$SUMMARY"

for U in $VARIANTS; do
  gate || break
  echo "$(date '+%F %T') CHECK $U" >> "$LOG"
  {
    echo "## $U"
    echo
  } >> "$SUMMARY"
  python3 bin/check_latterdayavenger.py --user "$U" >> "$OUT/${U}_public_check.txt" 2>&1
  echo "- public check exit: $?" >> "$SUMMARY"
  sed 's/^/    /' "$OUT/${U}_public_check.txt" >> "$SUMMARY"
  gate || break
  timeout 900 python3 -m igp.profile_history "$U" conf/instagram.cookies.haddamgoel.txt "$OUT/$U" 3 >> "$OUT/${U}_profile_history.log" 2>&1
  echo "- profile_history exit: $?" >> "$SUMMARY"
  if [ -f "$OUT/$U/${U}_timeline.jsonl" ]; then
    python3 - "$OUT/$U/${U}_timeline.jsonl" >> "$SUMMARY" <<'PY'
import json, sys, datetime
rows = []
for line in open(sys.argv[1], errors="ignore"):
    try:
        rows.append(json.loads(line))
    except Exception:
        pass
dates = sorted(r["taken_at"] for r in rows if isinstance(r.get("taken_at"), (int, float)))
print(f"- posts captured (3 rounds): {len(rows)}")
if dates:
    a = datetime.datetime.fromtimestamp(dates[0], datetime.timezone.utc).date()
    b = datetime.datetime.fromtimestamp(dates[-1], datetime.timezone.utc).date()
    print(f"- date range in capture: {a} .. {b}")
PY
  else
    echo "- posts captured: none (no timeline file)" >> "$SUMMARY"
  fi
  echo >> "$SUMMARY"
  echo "$(date '+%F %T') DONE $U" >> "$LOG"
done
echo "$(date '+%F %T') QUEUE COMPLETE summary: $SUMMARY" >> "$LOG"
