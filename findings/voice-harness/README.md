# Voice harness

Pearl trappings for the voice-bits distribution. Perl, Test::More,
run with prove. Opened Dec 15, 2026 at Justin's direction.

    prove -v t/

- t/00-boilerplate.t — harness works, holdings in place, columns present.
- t/01-voice-bits.t — the locked numbers: 300 turns, 149 Google
  marks, 101 within 2 s, agreement above 0.6 at k=3/4/5,
  k=3 voice sizes 127/96/77.

Numbers are locked so a future capture fails loudly instead of the
finding quietly going stale. The legitimate test comes next, after
the boilerplate is sorted: thresholds stated before scoring,
off-window control, hypothesis until it beats chance.
