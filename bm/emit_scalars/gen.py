#!/usr/bin/env python3
"""Generate the benchmark inputs in this directory.

Usage: python3 gen.py OUTDIR README

README is rapidyaml's README.md at commit b3e71fa2, which dq-crlf-readme.yml
embeds:

    git -C path/to/rapidyaml show b3e71fa232cb74cfb5d210445e91ed499d8e6aa0:README.md > README.b3e71fa2.md

The files come from fixed patterns and seeded random generators, and are
written as UTF-8 with LF line ends. With CPython 3.12, 3.13 and 3.14, the
output is the same as the files here, byte for byte; check it with
SHA256SUMS. Change the counts below to make larger or smaller files.
"""
import os
import random
import sys


def write(out, name, lines):
    with open(os.path.join(out, name), 'w', encoding='utf-8', newline='\n') as f:
        for line in lines:
            f.write(line)


def dq(s):
    """a double-quoted scalar which the parser reads back as s"""
    return '"' + (s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
                  .replace('\r', '\\r').replace('\t', '\\t')) + '"'


def sq(s):
    """a single-quoted scalar which the parser reads back as s"""
    return "'" + s.replace("'", "''") + "'"


LOREM = ("lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod "
         "tempor incididunt ut labore et dolore magna aliqua").split()


def lorem(rng, n):
    s = rng.choice(LOREM)
    while len(s) < n:
        s += ' ' + rng.choice(LOREM)
    s = s[:n]
    if s[-1] == ' ':
        s = s[:-1] + 'x'
    return s


# ---------------------------------------------------------------------------
# escapes in double-quoted scalars (#732 and #737)

def gen_syn(out):
    """syn-esc.yml, syn-c0.yml, syn-noesc.yml"""
    v = ['a\\"b\\\\c\\nd\\te\\"f\\"g\\nh',
         'line one\\nsay \\"hi\\" to C:\\\\path\\\\to\\\\file\\tand tab\\n']
    write(out, 'syn-esc.yml', ['\n'.join(f'k{i}: "{v[i % 2]}"' for i in range(20000)) + '\n'])
    rng = random.Random(1)
    c0 = ['\\x01', '\\x02', '\\x07', '\\x0b', '\\x0e', '\\x1a', '\\x1f', '\\0', '\\e']
    reg = ['\\"', '\\\\', '\\n', '\\t']
    lines, i, size = [], 0, 0
    while size < 950000:
        parts = []
        for _ in range(6):
            parts.append(rng.choice(['ab', 'word', 'x', 'text here']))
            parts.append(rng.choice(c0 if rng.random() < 0.6 else reg))
        line = f'k{i}: "{"".join(parts)}"\n'
        lines.append(line); size += len(line); i += 1
    write(out, 'syn-c0.yml', lines)
    words = ('the quick brown fox jumps over the lazy dog while seven wizards '
             'quietly judge boxing matches').split()
    lines, i, size = [], 0, 0
    while size < 950000:
        n = rng.randint(4, 30)
        line = f'k{i}: "{" ".join(rng.choice(words) for _ in range(n))}"\n'
        lines.append(line); size += len(line); i += 1
    write(out, 'syn-noesc.yml', lines)


def gen_dquo(out):
    """dquo-dense.yml, dquo-regex.yml, dq-dense1k.yml, dq-dense8k.yml"""
    write(out, 'dquo-dense.yml',
          ['k%d: "%s"\n' % (i, '\\"\\\\' * (8 + i % 40)) for i in range(6000)])
    reg = [r'^\\d+\\.\\d+(\\.\\d+)?$',
           r'C:\\Users\\builder\\AppData\\Local\\Temp\\cache',
           r'{\"name\": \"value\", \"list\": [1, 2, 3]}',
           r'(?i)^(?:https?|ftp)://[^\\s/$.?#].[^\\s]*$',
           r'\\\\server\\share\\dir\\file.txt',
           r'say \"hello\" and \"bye\" to \"them\"']
    write(out, 'dquo-regex.yml', [f'k{i}: "{reg[i % len(reg)]}"\n' for i in range(6000)])
    write(out, 'dq-dense1k.yml', [f'k{k}: {dq((chr(34) + chr(92)) * 512)}\n' for k in range(600)])
    write(out, 'dq-dense8k.yml', [f'k{k}: {dq((chr(34) + chr(92)) * 4096)}\n' for k in range(80)])


def gen_c2(out):
    """c2-dense.yml, c2-dense-dquo.yml: U+00A0..U+00BF only"""
    c2 = '\u00a9\u00ae\u00b0\u00b1\u00b5\u00b6'  # © ® ° ± µ ¶
    write(out, 'c2-dense.yml', [f'k{i}: {c2 * (3 + i % 12)}\n' for i in range(6000)])
    write(out, 'c2-dense-dquo.yml', [f'k{i}: "{c2 * (3 + i % 12)}"\n' for i in range(6000)])


def gen_dq_prefix(out):
    """dq-prefix1.yml, dq-prefixrep.yml, dq-prefixrep128.yml, tab-dense.yml"""
    cjk = ("的一是不了人我在有他这中大来上国个到说们为子和你地出道也时年得就那要下以生会自着去之过家学"
           "对可里后小么心多天而能好都然没日于起还发成事只作当想看文无开手十用主行方又如前所本见经头面公"
           "同三已老从动两长知民样现分将外但身些与高意进把法此实回二理美点月明")
    pre = '\n      \n'
    rng = random.Random(61)
    write(out, 'dq-prefix1.yml',
          [f'k{k}: {dq(pre + "".join(rng.choice(cjk) for _ in range(512)))}\n' for k in range(400)])
    rng = random.Random(62)
    write(out, 'dq-prefixrep.yml',
          [f'k{k}: {dq("".join(pre + "".join(rng.choice(cjk) for _ in range(16)) for _ in range(32)))}\n'
           for k in range(400)])
    rng = random.Random(63)
    write(out, 'dq-prefixrep128.yml',
          [f'k{k}: {dq("".join(pre + "".join(rng.choice(cjk) for _ in range(40)) for _ in range(14)))}\n'
           for k in range(400)])
    write(out, 'tab-dense.yml', [f'k{k}: {dq(("xx" + chr(9)) * 20 + "x")}\n' for k in range(8000)])


def gen_dq_crlf_tsv(out, readme_text):
    """dq-crlf-pure.yml, dq-crlf-readme.yml, dq-tsv-sparse.yml, dq-tsv-some.yml"""
    write(out, 'dq-crlf-pure.yml', [f'k{k}: {dq((chr(13) + chr(10)) * 512)}\n' for k in range(600)])
    text = readme_text.replace('\r\n', '\n').replace('\n', '\r\n')
    write(out, 'dq-crlf-readme.yml', [f'k{k}: {dq(text)}\n' for k in range(8)])
    write(out, 'dq-tsv-sparse.yml',
          [f'k{k}: {dq(("x" + chr(9) * 7 + chr(10)) * 64)}\n' for k in range(2000)])
    rng = random.Random(71)
    letters = 'abcdefghijklmnopqrstuvwxyz'

    def field():
        return ''.join(rng.choice(letters) for _ in range(rng.randint(3, 12)))
    lines = []
    for k in range(600):
        rows = []
        for _ in range(64):
            fs = [field() for _ in range(8)]
            fs[rng.randrange(8)] = ''
            rows.append(chr(9).join(fs))
        lines.append(f'k{k}: {dq(chr(10).join(rows) + chr(10))}\n')
    write(out, 'dq-tsv-some.yml', lines)


# ---------------------------------------------------------------------------
# plain scalars and text (#736 and #737)

def gen_long_short(out):
    """long.yml, short.yml"""
    rng = random.Random(1)
    alpha = 'abcdefghijklmnopqrstuvwxyz0123456789_-./'
    write(out, 'long.yml',
          [f'k{i}: ' + ''.join(rng.choice(alpha) for _ in range(20000)) + '\n' for i in range(40)])
    write(out, 'short.yml',
          [f'k{i}: ' + ''.join(rng.choice(alpha) for _ in range(rng.randint(3, 12))) + '\n'
           for i in range(20000)])


def gen_cjk_fr(out):
    """cjk-plain.yml, cjk-dquo.yml, cjk-nopunct.yml, fr-plain.yml"""
    cjk = [chr(c) for c in range(0x4e00, 0x4e00 + 2000)]
    punct = ['\uff0c', '\u3002', '\uff1a', '\uff08', '\uff09']  # CJK punctuation
    rng = random.Random(7)

    def text(n):
        return ''.join(rng.choice(punct) if rng.random() < 0.08 else rng.choice(cjk) for _ in range(n))
    write(out, 'cjk-plain.yml', [f'k{i}: {text(rng.randint(5, 60))}\n' for i in range(3000)])
    write(out, 'cjk-dquo.yml', [f'k{i}: "{text(rng.randint(5, 60))}"\n' for i in range(3000)])
    rng = random.Random(7)
    write(out, 'cjk-nopunct.yml',
          [f'k{i}: {"".join(rng.choice(cjk) for _ in range(rng.randint(5, 60)))}\n' for i in range(3000)])
    words = ['été', 'déjà', 'garçon', 'où', 'très', 'élève', 'château', 'Noël', 'cœur', 'naïve',
             'la', 'le', 'de', 'et', 'un', 'une', 'pour', 'avec', 'dans', 'sur', 'mais', 'nous',
             'vous', 'il', 'elle', 'que', 'qui']
    nb = '\u00a0'  # NBSP, before ! and ? and inside guillemets
    rng = random.Random(11)

    def sentence():
        s = ' '.join(rng.choice(words) for _ in range(rng.randint(4, 14)))
        r = rng.random()
        if r < 0.3:
            return f'«{nb}{s}{nb}»'
        return s + (f'{nb}!' if r < 0.6 else f'{nb}?')
    write(out, 'fr-plain.yml', [f'k{i}: {sentence()}\n' for i in range(3000)])


def gen_colon(out):
    """colon-early.yml, colon-log.yml, colon-dense.yml"""
    rng = random.Random(11)

    def text(n):
        words, length = [], 0
        while length < n:
            w = rng.choice(LOREM); words.append(w); length += len(w) + 1
        return ' '.join(words)[:n].rstrip()
    write(out, 'colon-early.yml', [f'k{k}: http://example.org/{k} {text(20000)}x\n' for k in range(40)])
    write(out, 'colon-log.yml',
          [f'- 2026-12-11T12:{k % 60:02d}:{(k * 7) % 60:02d}Z host{k % 9} app[{k}]:x {text(rng.randint(60, 160))}x\n'
           for k in range(20000)])
    lines = []
    for k in range(20000):
        n = rng.randint(4, 30)
        lines.append('- ' + ' '.join(f'{(k + j) % 24:02d}:{j % 60:02d}:{(k * j) % 60:02d}' for j in range(n)) + '\n')
    write(out, 'colon-dense.yml', lines)


def gen_mid(out):
    """mid-text.yml, mid-colon.yml, mid-config.yml: values of 16-31 bytes, and a config-like mix"""
    rng = random.Random(1)
    write(out, 'mid-text.yml', [f'k{k}: {lorem(rng, rng.randint(16, 31))}\n' for k in range(20000)])
    rng = random.Random(2)
    lines = []
    for k in range(20000):
        n = rng.randint(16, 31)
        s = list(lorem(rng, n))
        p = rng.randint(1, n - 2)
        if rng.random() < 0.8:  # valid in a plain scalar
            c = rng.choice(':#')
            s[p] = c
            if c == ':' and s[p + 1] == ' ':
                s[p + 1] = 'x'
            if c == '#' and s[p - 1] == ' ':
                s[p - 1] = 'x'
        else:  # not valid in a plain scalar
            s[p] = ':'; s[p + 1] = ' '
        lines.append(f'k{k}: {sq("".join(s))}\n')
    write(out, 'mid-colon.yml', lines)
    rng = random.Random(3)
    keys = ("name image imagePullPolicy containerPort protocol mountPath readOnly "
            "terminationGracePeriodSeconds serviceAccountName restartPolicy schedule command args "
            "value valueFrom secretKeyRef configMapKeyRef url path timeout retries description").split()

    def val():
        r = rng.random()
        if r < 0.15:
            return (f'{rng.choice(["nginx", "redis", "postgres", "registry.example.com/team/app"])}:'
                    f'{rng.randint(1, 20)}.{rng.randint(0, 30)}.{rng.randint(0, 9)}-alpine')
        if r < 0.30:
            return '/' + '/'.join(rng.choice(["var", "lib", "app", "data", "etc", "config", "usr", "local", "share", "logs"])
                                  for _ in range(rng.randint(2, 5)))
        if r < 0.40:
            return f'https://{rng.choice(["example.com", "api.example.org", "cdn.example.net"])}/{rng.choice(LOREM)}/{rng.randint(1, 999)}'
        if r < 0.50:
            return f'2026-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}T{rng.randint(0, 23):02d}:{rng.randint(0, 59):02d}:00Z'
        if r < 0.60:
            return str(rng.randint(0, 65535))
        if r < 0.70:
            return rng.choice(["true", "false", "Always", "IfNotPresent", "TCP", "UDP", "OnFailure"])
        if r < 0.80:
            return f'{rng.choice(LOREM)}-{rng.choice(LOREM)}-{rng.randint(1, 99)}'
        return lorem(rng, rng.randint(8, 60))
    lines = []
    for d in range(2500):
        lines.append(f'- name: {rng.choice(LOREM)}-{d}\n')
        for _ in range(rng.randint(4, 8)):
            lines.append(f'  {rng.choice(keys)}{rng.randint(0, 99)}: {sq(val())}\n')
    write(out, 'mid-config.yml', lines)


def gen_url_hash(out):
    """url32.yml, hash-early.yml: map values"""
    rng = random.Random(64)
    alnum = 'abcdefghijklmnopqrstuvwxyz0123456789'
    lines = []
    for k in range(10000):
        n = rng.randint(32, 40) - len('https://example.com/')
        lines.append(f'k{k}: https://example.com/{"".join(rng.choice(alnum) for _ in range(n))}\n')
    write(out, 'url32.yml', lines)
    rng = random.Random(65)
    lines = []
    for k in range(10000):
        n = rng.randint(40, 64)
        s = rng.choice(['C#', 'F#', 'x#', 'a#b']) + ' ' + rng.choice(LOREM)
        while len(s) < n:
            s += ' ' + rng.choice(LOREM)
        s = s[:n]
        if s[-1] == ' ':
            s = s[:-1] + 'x'
        lines.append(f'k{k}: {s}\n')
    write(out, 'hash-early.yml', lines)


def gen_seq(out):
    """seq-*.yml: block sequences of plain scalars of one kind each"""
    words = ("the of and to in is was for on that with as by at from it be this are an or which have not "
             "its one has but were had after also first new two time been other into more year city school "
             "Lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut "
             "labore et dolore magna aliqua 2024 v1.2 3.14 e.g. data-set foo_bar x86-64 utf-8 a/b (see) end,").split()
    hosts = "alpha beta gamma delta example github gitlab docs api cdn static img files mirror".split()
    tlds = "com org io net dev".split()
    pathchars = "abcdefghijklmnopqrstuvwxyz0123456789-_"

    def text(rng, n):
        s = rng.choice(words)
        while len(s) < n:
            s += ' ' + rng.choice(words)
        s = s[:n].rstrip()
        while len(s) < n:
            s += 'x'
        assert ':' not in s and '#' not in s
        return s

    def url(rng, n):
        s = rng.choice(['https://', 'http://']) + rng.choice(hosts) + '.' + rng.choice(tlds) + '/'
        while len(s) < n:
            s += rng.choice(pathchars) if rng.random() > 0.1 else '/'
        s = s[:n]
        return s if s[-1] != '/' else s[:-1] + 'z'

    def put(name, seed, count, gen):
        rng = random.Random(seed)
        write(out, name, [f'- {gen(rng)}\n' for _ in range(count)])

    def hashed(rng):
        n = rng.randint(40, 64)
        s = rng.choice(['C#', 'F#', 'x#y', 'issue#12', 'a#b', 'obj#3']) + ' ' + text(rng, n)
        return s[:n].rstrip() or 'x'

    def early(rng):
        u = url(rng, rng.randint(24, 40))
        return u + ' ' + text(rng, 1024 - len(u) - 1)

    def late(rng):
        s = text(rng, 1024)
        k = rng.randint(1024 - 64, 1024 - 12)
        return s[:k] + ' 3:2 ' + s[k + 5:]
    put('seq-url.yml', 81, 20000, lambda r: url(r, r.randint(32, 40)))
    put('seq-hash.yml', 82, 20000, hashed)
    put('seq-short.yml', 83, 40000, lambda r: text(r, r.randint(8, 31)))
    put('seq-mid.yml', 84, 20000, lambda r: text(r, r.randint(32, 64)))
    put('seq-c256.yml', 85, 3000, lambda r: text(r, 256))
    put('seq-c1k.yml', 86, 800, lambda r: text(r, 1024))
    put('seq-c4k.yml', 87, 200, lambda r: text(r, 4096))
    put('seq-e1k.yml', 88, 800, early)
    put('seq-late1k.yml', 89, 800, late)
    # no randomness: the shortest URLs and '#' scalars, padded with 'a'
    write(out, 'seq-url-aaa.yml', ['- ' + 'https://'.ljust(range(32, 41)[i % 9], 'a') + '\n' for i in range(20000)])
    write(out, 'seq-hash-aaa.yml', ['- ' + 'aa#'.ljust(range(40, 65)[i % 25], 'a') + '\n' for i in range(20000)])


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    out = sys.argv[1]
    with open(sys.argv[2], encoding='utf-8') as f:
        readme = f.read()
    if not readme:
        sys.exit(f'{sys.argv[2]} is empty: give the README of rapidyaml at b3e71fa2')
    os.makedirs(out, exist_ok=True)
    gen_syn(out)
    gen_dquo(out)
    gen_c2(out)
    gen_dq_prefix(out)
    gen_dq_crlf_tsv(out, readme)
    gen_long_short(out)
    gen_cjk_fr(out)
    gen_colon(out)
    gen_mid(out)
    gen_url_hash(out)
    gen_seq(out)


if __name__ == '__main__':
    main()
