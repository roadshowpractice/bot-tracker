# Dan / Joe / Derek — workout, 2026-12-22

Xmojo live `xpcwX-84EP0`, 2:13:21 (8,001s). Known-human control:
Justin picked it before any SRT. People are real humans, not to be
harassed, no robot casting for anyone. Whisper SRT is ours, labeled;
no provider SRT.

![Card](DAN-JOE-DEREK-WORKOUT-CARD.png)

## The difference in one line

Joe and Derek are **present**: they do turn-taking, interruption,
screen-sharing, chat-reading, and resuming. Dan is **excerpted as a
voice**: he monologues inside played clips, gets paused / talked over /
resumed, and never answers them in audio. His one live channel is
**text chat, ~1:03–1:09**, which the hosts read aloud.

## Counts

| Measure | Value |
|---|---|
| Turns | 8,844 SRT cues = pipeline segments, **not proven speaker changes** |
| Words in SRT | 22,572 (~169 wpm over 2:13:21; 2.55 words/cue; mean cue 0.78s) |
| Scenes | 46, cropped-band th0.40 — 1 per 174s, last at 2:09:33 |
| dHash (8×8, Hamming ≤5) | 35 groups, largest 5, 29 singletons (63%) |
| Non-singleton scene groups | [10,12,15,21,23] [11,13,14] [16,18,22] [1,7] [17,19] [38,40] |
| Name in SRT cues | Dan 119, McClellan 21, Derek 13, Joe 11 |

Name counts are mentions, not speaking time. The SRT has no speaker
labels, so Joe-vs-Derek cue counts cannot be assigned from SRT alone —
that needs diarization. Roles below come from named actions in the
transcript itself.

## Joe — present, host

- Opens: "Welcome back to Hellfire Agency live" (0:00:04), introduces
  MythVision/Derek as in-studio guest, identifies himself ~0:01:12
  (Xmojo / Joe Rawlins, Whisper spelling), brings the opening hymn.
- Controls the stage: screen-shares the Facebook post (~0:14:34),
  shares Dan videos, goes full-screen, manages audio/volume.
- Admits the framing: at Dan's chat arrival he cops to clickbaiting
  "harder than Derek did" (~1:04).
- Talks **to** Dan in chat ("Hey Dan, you don't know me, but I love
  your work") — second person to a text participant, not a co-speaker.

## Derek — present, guest

- MythVision guest, streaming on both sides (0:00:11–0:00:16).
- Brings/queues the Dan video stack: counts his remaining videos
  9 → 8 at 0:21:26; hosts later count 7, then "three more", "two
  left", "final Dan McClellan video" (1:37:05).
- Reacts in real time: interrupts clips, comments on how young Dan
  looks five years ago (0:20:03), asks to watch another (0:21:41).
- Reads Dan's chat comment aloud on request (~1:07:19, "Read it out
  loud, brother") — Dan's live words reach audio only through a host.

## Dan — excerpted voice, live only in chat

- Never a live audio participant. He enters when a clip is played or
  his text is read: read-aloud Facebook comments ~0:16:28; clips
  anchored ~0:19:14, 0:21:56, ~0:35:30, 0:54:54, 0:56:39, resumed
  1:02:21 and 1:09:21, ~1:20:30, final clip 1:37:16.
  (Anchors, not exact Dan-speaking totals: hosts talk over clip edges,
  so boundary-precise Dan time would be false precision.)
- Formulaic self-intro inside clips, twice: "Hey everybody, I'm Dan
  McClellan, I'm a scholar of the Bible and religion" (0:22:04,
  0:56:47) — a recorded-video signature the live hosts never produce.
- Monologue structure: no turn-taking, no response to interruption;
  hosts pause him mid-argument, discuss, then resume the same clip.
- Live presence is text: hosts spot him in chat ~1:02:56 ("look who's
  in the chat… the man himself"), thank him for showing up, read his
  Trinitarianism comment aloud ~1:07:22, note he "responded again"
  ~1:08:47. That is a third channel — present in chat, excerpted in
  voice, absent as a scene participant.
- Source family confirmed from SRT: Mormon Stories / John Dehlin
  (hosts at 1:10:55 and 1:38:19). Episode-level ID iPIr68f27VQ is
  candidate-consistent, not SRT-proved.

## Picture side (scenes / dHash)

46 scenes over 133 minutes is a static live layout, not edited video.
dHash grouping does **not** collapse to 3 voices: 35 groups, 63%
singletons. Host layouts recur in small groups (largest 5); excerpt /
screen-share frames are mostly unique. So picture alone cannot count
Dan as a participant — the present-vs-excerpt distinction is carried
by audio structure (turn-taking vs monologue) and host introductions,
exactly what a robot long would have to fake.

## WHERE

- SRT copy: `~/workspace/goals/xmojo-mimesis-known-human-control/hidden_files/youtube__xpcwX-84EP0.srt`
- Prior write-up: `~/workspace/your_files/xmojo-mimesis/XMOJO-MIMESIS-2026-12-22.md`
- Pearl provenance/scenes: `~/repos/dl_wm/outputs/mimesis_xpcwX-84EP0_2026-12-21/`
- Pearl media/SRT: `~/repos/dl_wm/outputs/2026-12-21/youtube__xpcwX-84EP0/`
- Dan source grab (candidate): Pearl `~/repos/dl_wm/outputs/mimesis_dan_source_iPIr68f27VQ/`
- Nothing published to a public page.
