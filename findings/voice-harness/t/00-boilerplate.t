#!/usr/bin/env perl
# Boilerplate: the harness itself works, holdings are where we left them.
use strict; use warnings;
use Test::More;

my $base = "$ENV{HOME}/repos/dl_wm/outputs/2026-12-06/youtube__t_0J3UYn1b0";

ok(-d $base, 'protolith holdings dir exists');
ok(-f "$base/per_turn_pitch/per_turn_pitch.tsv", 'per-turn pitch table exists');
ok(-f "$base/google_srt/t_0J3UYn1b0.en-orig.srt", 'google SRT exists');
ok(-f "$base/audio_scene_split/segments.tsv", 'turn segments exist');

open my $fh, '<', "$base/per_turn_pitch/per_turn_pitch.tsv" or die $!;
my @lines = <$fh>; close $fh;
is(scalar(@lines), 301, '300 turns + header');

my $header = $lines[0]; $header =~ s/\r?\n$//;
my @cols = split /\t/, $header;
ok((grep { $_ eq 'cluster_k3' } @cols), 'cluster_k3 column present');
ok((grep { $_ eq 'pitch_median_hz' } @cols), 'pitch column present');

done_testing();
