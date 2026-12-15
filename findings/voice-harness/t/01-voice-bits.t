#!/usr/bin/env perl
# The bits, compared under harness. Numbers locked Dec 15, 2026;
# if a future capture changes them, the test fails loudly instead
# of the finding quietly going stale.
use strict; use warnings;
use Test::More;

my $base = "$ENV{HOME}/repos/dl_wm/outputs/2026-12-06/youtube__t_0J3UYn1b0";

open my $fh, '<', "$base/per_turn_pitch/per_turn_pitch.tsv" or die $!;
my $header = <$fh>; $header =~ s/\r?\n$//;
my @cols = split /\t/, $header;
my @turns;
while (<$fh>) { s/\r?\n$//; my @v = split /\t/; my %r; @r{@cols} = @v; push @turns, \%r; }
close $fh;

open my $gf, '<', "$base/google_srt/t_0J3UYn1b0.en-orig.srt" or die $!;
my @changes; my $start;
while (<$gf>) {
    if (/^(\d+):(\d+):(\d+),(\d+)\s*-->/) { $start = $1*3600 + $2*60 + $3 + $4/1000; }
    elsif (/>>/ && defined $start) { push @changes, $start; $start = undef; }
}
close $gf;

is(scalar(@turns), 300, '300 turns');
is(scalar(@changes), 149, '149 google voice-change marks');

my @bounds = map { $turns[$_]{start_s} } 1 .. $#turns;
sub nearest {
    my ($t) = @_; my ($best, $bestd);
    for my $j (0 .. $#bounds) {
        my $d = abs($bounds[$j] - $t);
        if (!defined $bestd || $d < $bestd) { ($best, $bestd) = ($j, $d); }
    }
    return ($best, $bestd);
}

my $within2 = grep { (nearest($_))[1] <= 2 } @changes;
is($within2, 101, '101 marks within 2s of a turn boundary');

for my $k (3, 4, 5) {
    my $col = "cluster_k$k";
    my ($agree, $total) = (0, 0);
    for my $t (@changes) {
        my ($j, $d) = nearest($t);
        next if $d > 2;
        $total++;
        $agree++ if $turns[$j]{$col} ne $turns[$j+1]{$col};
    }
    cmp_ok($agree / $total, '>', 0.6, "k=$k agreement with google above 0.6");
}

my %counts;
$counts{$_->{cluster_k3}}++ for @turns;
is_deeply([@counts{1,2,3}], [127, 96, 77], 'k=3 voice sizes 127/96/77');

done_testing();
