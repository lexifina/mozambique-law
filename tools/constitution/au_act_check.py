"""Check international/constitutive-act-of-the-african-union/ against a fresh OCR of the African Union's scan.

    python -X utf8 tools/constitution/au_act_check.py     (run from the repository root)

Downloads the certified copy of the Portuguese text published by the African Union Commission (a page scan),
prints its sha256, reads pages 2-22 with Tesseract (Portuguese model `por`) and compares the words of the
transcription (lower case, letters and digits; '#' heading markers kept as words) with the OCR in order. The
differences printed should be OCR misreadings only: paragraph numbers the OCR misses, words it runs together and
accented capitals it drops. Needs Python 3.10+, pypdfium2 and Tesseract (set TESSERACT to its path and
TESSDATA_PREFIX for its data if not on PATH).
"""
import difflib, hashlib, os, re, subprocess, sys, tempfile, urllib.request

URL = 'https://au.int/sites/default/files/treaties/7758-treaty-0021_-_CONSTITUTIVE_ACT_OF_THE_AFRICAN_UNION_P.pdf'
DIR = 'international/constitutive-act-of-the-african-union'
TESS = os.environ.get('TESSERACT', 'tesseract')


def words(t):
    return re.findall(r'\w+', t.lower())


def main():
    raw = urllib.request.urlopen(urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0'}), timeout=300).read()
    print('sha256', hashlib.sha256(raw).hexdigest())
    import pypdfium2 as pdfium
    with tempfile.TemporaryDirectory() as d:
        pdf = os.path.join(d, 'a.pdf')
        open(pdf, 'wb').write(raw)
        doc = pdfium.PdfDocument(pdf)
        text = []
        for i in range(1, 22):
            bm = doc[i].render(scale=4.0, grayscale=True)
            w, h, st, buf = bm.width, bm.height, bm.stride, bytes(bm.buffer)
            p = os.path.join(d, 'p.pgm')
            open(p, 'wb').write(b'P5\n%d %d\n255\n' % (w, h) + b''.join(buf[y * st:y * st + w] for y in range(h)))
            subprocess.run([TESS, p, os.path.join(d, 'p'), '-l', 'por', '--psm', '4'], capture_output=True,
                           env=dict(os.environ, OMP_THREAD_LIMIT='1'))
            text.append(open(os.path.join(d, 'p.txt'), encoding='utf8').read())
        doc.close()
    tr = []
    names = sorted(f for f in os.listdir(DIR) if f.startswith('art-'))
    for f in ['preamble.md'] + names + ['closing.md']:
        if True:
            t = open(os.path.join(DIR, f), encoding='utf8').read()
            tr += words('\n'.join(l.lstrip('#').strip() for l in t.split('\n')))
    ocr = words('\n'.join(text))
    sm = difflib.SequenceMatcher(None, ocr, tr, autojunk=False)
    matched = sum(m.size for m in sm.get_matching_blocks())
    print(f'transcription {len(tr)} words, {matched} matched in order with the scan ({matched / max(len(tr), 1):.4f})')
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != 'equal' and j2 > j1:
            print(' ', op, ' '.join(ocr[i1:i2])[:60], '->', ' '.join(tr[j1:j2])[:60])


if __name__ == '__main__':
    main()
