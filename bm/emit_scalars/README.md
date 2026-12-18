# Inputs for emitting scalars

Generated YAML files used to measure the emitter in rapidyaml
[#732](https://github.com/biojppm/rapidyaml/pull/732),
[#736](https://github.com/biojppm/rapidyaml/pull/736) and
[#737](https://github.com/biojppm/rapidyaml/pull/737): the escapes written in
double-quoted scalars, and the queries which choose the style of a scalar.
Each targets particular code paths, and most are stress or edge cases made of
random or repeated patterns: they are not representative of common
documents. They are for reproducing the results of these PRs, not for adding
as a whole to the default benchmarks. No `bm-cases.txt` lists them, so the
benchmarks of rapidyaml do not run on them by default.

`gen.py` makes all of them from fixed patterns and seeded random generators,
and `SHA256SUMS` has their hashes. `dq-crlf-readme.yml` embeds rapidyaml's
[`README.md` at b3e71fa2](https://github.com/biojppm/rapidyaml/blob/b3e71fa232cb74cfb5d210445e91ed499d8e6aa0/README.md),
which is under rapidyaml's license, in
[`LICENSE.rapidyaml.txt`](LICENSE.rapidyaml.txt). To make the files again
with CPython 3.12, 3.13 or 3.14, and check them, from this directory:

```sh
set -e
src=$PWD
work=$(mktemp -d)
git -C path/to/rapidyaml show b3e71fa232cb74cfb5d210445e91ed499d8e6aa0:README.md > "$work/README.md"
python3 -I gen.py "$work/out" "$work/README.md"
(cd "$work/out" && sha256sum -c "$src/SHA256SUMS")
```

The counts in `gen.py` set the sizes of the files. `.gitattributes` keeps git
from changing their line ends, so that they keep these hashes on any
checkout.

## How they were used

Each run read the file once and parsed it twice: into a tree with
`parse_in_arena()` and, from a copy, into the events of the ievt handler. It
then repeated one full emit N times into a reused buffer of 4 MiB. N was
100,000,000 divided by the size of the file in bytes, rounded down, and at
least 200. The user-space cycles of one emit are those of the run, less the
least of three runs with N = 0, divided by N.

- For #732, each emit was `emit_json()` on the tree, or the ievt emitter
  writing JSON from the events. Neither cleared the style flags read from
  the file.
- For #736 and #737, each emit was `emit_yaml()` on the tree. For the runs
  marked *chosen* below, the styles of all the nodes, containers too, were
  first cleared with `clear_style(root_id(), true)`, so that the emitter
  chose them; for those marked *parsed*, the styles read from the file were
  kept.

The "Used in" column below gives the PRs for which a file was read by
selected comparisons of whole emits or by review tests. Not every file has a
separately published result, and some files were also used in other
experiments. In the
[comparison posted in a review thread of #736](https://github.com/biojppm/rapidyaml/pull/736#discussion_r4943988494),
the files called `r8-*.yml` are the `seq-*.yml` here with the same suffix.

## Files

Unless noted, a file is a block map of the keys `k0`, `k1`, ..., with one
value each. Lengths are those of the values as parsed: in the file, TAB, LF,
CR, `"` and `\` are escaped in the double-quoted values.

| File | Values | Used in |
|---|---|---|
| `syn-noesc.yml` | double-quoted, of 4-30 words, without escapes | #732; #737 (chosen, parsed) |
| `syn-esc.yml` | 20,000 double-quoted, alternately two short strings full of `\"`, `\\`, `\n` and `\t` | #732; #736 (chosen); #737 (chosen, parsed) |
| `syn-c0.yml` | double-quoted, of 6 pieces of text each followed by an escape; about 60% of the escapes are of C0 controls other than TAB and LF, such as `\x01`, `\0` and `\e` | #732 |
| `long.yml` | 40 plain, of 20,000 characters from `[a-z0-9_./-]` | #736 (chosen); #737 (chosen, parsed) |
| `short.yml` | 20,000 plain, of 3-12 characters from the same set | #736 (chosen); #737 (chosen, parsed) |
| `fr-plain.yml` | 3,000 plain, of French words, with a NBSP before `!` and `?` and inside guillemets | #736 (chosen); #737 (chosen, parsed) |
| `cjk-plain.yml` | 3,000 plain, of 5-60 CJK characters, about 8% of them punctuation (`，。：（）`) | #736 (chosen); #737 (chosen, parsed) |
| `cjk-nopunct.yml` | the same, without the punctuation | #736 (chosen); #737 (chosen, parsed) |
| `cjk-dquo.yml` | as in `cjk-plain.yml`, double-quoted | #737 (chosen, parsed) |
| `colon-early.yml` | 40 plain: a URL, then about 20,000 bytes of words | #736 (chosen); #737 (chosen) |
| `colon-log.yml` | a block sequence of 20,000 plain log lines, with three `:` in their first 40 bytes and none after | #736 (chosen); #737 (chosen) |
| `colon-dense.yml` | a block sequence of 20,000 plain lists of times `hh:mm:ss` | #736 (chosen); #737 (chosen) |
| `url32.yml` | 10,000 plain URLs of 32-40 bytes | #736 (chosen); #737 (chosen) |
| `hash-early.yml` | 10,000 plain, of 40-64 bytes of words, with a `#` at the second byte and no `:` | #736 (chosen); #737 (chosen) |
| `c2-dense.yml` | 6,000 plain, of 18-84 characters from `©®°±µ¶` (U+00A0..U+00BF) | #737 (chosen) |
| `c2-dense-dquo.yml` | the same, double-quoted | #737 (parsed) |
| `dquo-dense.yml` | 6,000 double-quoted, of 8-47 pairs of `"` and `\` | #737 (chosen, parsed) |
| `dquo-regex.yml` | 6,000 double-quoted regular expressions, Windows paths, JSON and quoted text | #737 (chosen, parsed) |
| `dq-dense1k.yml` | 600 double-quoted, of 512 pairs of `"` and `\` | #737 (parsed) |
| `dq-dense8k.yml` | 80 double-quoted, of 4,096 pairs | #737 (parsed) |
| `dq-prefix1.yml` | 400 double-quoted: LF, 6 spaces and LF, then 512 CJK characters | #737 (parsed) |
| `dq-prefixrep.yml` | 400 double-quoted: LF, 6 spaces, LF and 16 CJK characters, 32 times | #737 (parsed) |
| `dq-prefixrep128.yml` | the same with 40 CJK characters, 14 times | #737 (parsed) |
| `tab-dense.yml` | 8,000 double-quoted: `xx` and a TAB 20 times, then `x` | #737 (chosen) |
| `dq-crlf-pure.yml` | 600 double-quoted, of 512 CRLF line breaks | #737 (parsed) |
| `dq-crlf-readme.yml` | 8 double-quoted copies of rapidyaml's `README.md`, with CRLF line breaks | #737 (parsed) |
| `dq-tsv-sparse.yml` | 2,000 double-quoted, of 64 TSV rows of 8 fields, 7 of them empty | #737 (parsed) |
| `dq-tsv-some.yml` | 600 double-quoted, of 64 TSV rows of 8 fields of 3-12 letters, one of them empty | #737 (parsed) |
| `mid-text.yml` | 20,000 plain, of 16-31 bytes of words | #736 (chosen) |
| `mid-colon.yml` | 20,000 single-quoted, of 16-31 bytes of words with a `:` or `#`, which makes about 1 in 5 of them invalid as plain scalars | #736 (chosen) |
| `mid-config.yml` | a block sequence of 2,500 maps, each with a plain `name` and 4-8 single-quoted values of 1-60 bytes: images, paths, URLs, times, numbers and words. 19 of the maps have a key twice, which some parsers reject, and others keep only once | #736 (chosen) |
| `seq-url.yml` | a block sequence of 20,000 plain URLs of 32-40 bytes | #736 (chosen) |
| `seq-url-aaa.yml` | a block sequence of 20,000 plain scalars of 32-40 bytes: `https://`, then `a` | #736 (chosen) |
| `seq-hash.yml` | a block sequence of 20,000 plain scalars of 39-64 bytes of words, with a `#` in their first 6 bytes and no `:` | #736 (chosen) |
| `seq-hash-aaa.yml` | a block sequence of 20,000 plain scalars of 40-64 bytes: `aa#`, then `a` | #736 (chosen) |
| `seq-short.yml` | a block sequence of 40,000 plain scalars of 8-31 bytes of words, without `:` or `#` | #736 (chosen) |
| `seq-mid.yml` | the same, 20,000 of 32-64 bytes | #736 (chosen) |
| `seq-c256.yml` | the same, 3,000 of 256 bytes | #736 (chosen) |
| `seq-c1k.yml` | the same, 800 of 1,024 bytes | #736 (chosen) |
| `seq-c4k.yml` | the same, 200 of 4,096 bytes | #736 (chosen) |
| `seq-e1k.yml` | a block sequence of 800 plain scalars of 1,024 bytes: a URL, then words | #736 (chosen) |
| `seq-late1k.yml` | a block sequence of 800 plain scalars of 1,024 bytes of words, with a `:` in the last 64 bytes | #736 (chosen) |
