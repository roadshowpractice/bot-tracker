#!/usr/bin/env perl
# voice_bits_test.pl — compare the bits: turns, pitch clusters, Google marks.
# Written in Perl at Justin's direction, Dec 15, 2026. Ziggy (Muse), a robot.
use strict; use warnings;

my $base = "$ENV{HOME}/repos/dl_wm/outputs/2026-12-06/youtube__t_0J3UYn1b0";

# --- load per-turn pitch table ---
open my $fh, '<', "$base/per_turn_pitch/per_turn_pitch.tsv" or die $!;
my $header = <$fh>; chomp $header; $header =~ s/\r$//;
my @cols = split /\t/, $header;
my @turns;
while (<$fh>) {
    chomp; s/\r$//; my @v = split /\t/;
    my %r; @r{@cols} = @v;
    push @turns, \%r;
}
close $fh;
print "turns: ", scalar(@turns), "\n";

# --- Google voice-change marks ---
open my $gf, '<', "$base/google_srt/t_0J3UYn1b0.en-orig.srt" or die $!;
my @changes; my $start;
while (<$gf>) {
    if (/^(\d+):(\d+):(\d+),(\d+)\s*-->/) {
        $start = $1*3600 + $2*60 + $3 + $4/1000;
    } elsif (/>>/ && defined $start) {
        push @changes, $start; $start = undef;
    }
}
close $gf;
print "google voice-change marks: ", scalar(@changes), "\n";

# --- boundaries between turns ---
my @bounds = map { $turns[$_]{start_s} } 1 .. $#turns;

sub nearest_boundary {
    my ($t) = @_;
    my ($best, $bestd);
    for my $j (0 .. $#bounds) {
        my $d = abs($bounds[$j] - $t);
        if (!defined $bestd || $d < $bestd) { ($best, $bestd) = ($j, $d); }
    }
    return ($best, $bestd);
}

my %within;
for my $t (@changes) {
    my (undef, $d) = nearest_boundary($t);
    $within{$_}++ for grep { $d <= $_ } (0.5, 1, 2, 3);
}
print "marks within $_ s of a turn boundary: $within{$_}\n" for (0.5, 1, 2, 3);

# --- label agreement at Google-marked boundaries, per k ---
for my $k (2 .. 6) {
    my $col = "cluster_k$k";
    my ($agree, $total) = (0, 0);
    for my $t (@changes) {
        my ($j, $d) = nearest_boundary($t);
        next if $d > 2;
        $total++;
        $agree++ if $turns[$j]{$col} ne $turns[$j+1]{$col};
    }
    my $base_changes = grep { $turns[$_]{$col} ne $turns[$_+1]{$col} } 0 .. $#turns-1;
    printf "k=%d agreement %.2f (%d/%d) baseline %.2f\n",
        $k, $agree/$total, $agree, $total, $base_changes/$#turns;
}

# --- pitch spread per k=3 voice ---
for my $c (1 .. 3) {
    my @p = sort { $a <=> $b }
            map { $_->{pitch_median_hz} }
            grep { $_->{cluster_k3} == $c && $_->{pitch_median_hz} } @turns;
    printf "voice %d: %d turns, pitch p10 %.0f median %.0f p90 %.0f Hz\n",
        $c, scalar(@p), $p[int(@p*0.1)], $p[int(@p/2)], $p[int(@p*0.9)];
}
print "done. the bits compared.\n";
