"""Passive static HTML or plain-text inventory. No network, scripts or external assets."""
import argparse
import json
import math
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from statistics import median


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.counts = Counter()
        self.parts = []
        self.skip = 0
        self.identities = []

    def handle_starttag(self, tag, attrs):
        if tag in ('style','script','template','title','noscript'):
            self.skip += 1
            self.counts[tag] += 1
        if self.skip:
            return
        a = dict(attrs)
        role = a.get('role')
        if role in ('tab','tabpanel','radio','checkbox','switch'):
            self.counts[role] += 1
        if tag in ('table','figure','img','svg','canvas','section','article','a','select','textarea','button','details'):
            self.counts[tag] += 1
        if tag == 'input' and a.get('type') != 'hidden':
            self.counts['input'] += 1
        if tag in ('input','textarea','select','button') or role in ('tab','button','radio','checkbox','switch'):
            if a.get('type') != 'hidden':
                self.counts['controls'] += 1
        if tag in ('h1','h2','h3','h4','h5','h6'):
            self.counts['headings'] += 1
        tokens = (a.get('class') or '').split()
        if tokens:
            self.identities.append(tag+'.'+'.'.join(sorted(tokens)))
        for name in ('card','question','scenario'):
            if name in tokens or 'data-'+name in a:
                self.counts[name+'_candidates'] += 1
        if tag in ('p','li','div','section','tr','article','br','h1','h2','h3','h4','h5','h6'):
            self.parts.append('\n\n')

    def handle_endtag(self, tag):
        if tag in ('style','script','template','title','noscript'):
            self.skip = max(0,self.skip-1)
        if not self.skip and tag in ('p','li','div','td','button','article'):
            self.parts.append('\n\n' if tag in ('p','li','article') else ' ')

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def syllables(word):
    w = word.lower()
    return max(1, len(re.findall('[aeiouy]+', w)) - int(w.endswith('e') and not w.endswith('le')))


def distribution(seq):
    if not seq:
        return None
    return dict(mean=round(sum(seq)/len(seq),2), median=median(seq),
                p90=sorted(seq)[math.ceil(.9*len(seq))-1], maximum=max(seq))


def inventory(text, html=False):
    page = Page()
    if html:
        page.feed(text)
        page.close()
        text = ''.join(page.parts)
    paragraphs = [' '.join(p.split()) for p in re.split(r'\n\s*\n', text) if p.strip()]
    words = lambda s: re.findall(r"[^\W_]+(?:[-’'][^\W_]+)*", s)
    sentences = [s for p in paragraphs for s in re.split(r'(?<=[.!?])\s+', p) if words(s)]
    lengths = [len(words(s)) for s in sentences]
    total = sum(lengths)
    acronyms = Counter(re.findall(r'\b[A-Z]{2,}[A-Z0-9]*\b', text))
    numbers = re.findall(r'(?<!\w)\$?\d[\d,]*(?:\.\d+)?[%kK]?', text)
    ids = re.findall(r'\b(?:[A-Z]+-\d+|\w+_\w+|(?=[a-f0-9]*\d)[a-f0-9]{7,40})\b', text)
    metrics = dict(sentence_words=distribution(lengths),
                   paragraph_words=distribution([len(words(p)) for p in paragraphs]),
                   acronym_candidates=dict(acronyms))
    if total:
        for k,n in [('acronyms',sum(acronyms.values())),('numbers',len(numbers)),('identifiers',len(ids))]:
            metrics[k+'_per_1000_words'] = round(1000*n/total,2)
    english = re.findall(r"\b[A-Za-z]+\b", text)
    if len(english)>=100 and len(sentences)>=3 and len(english)>=.7*total:
        spw = sum(map(syllables,english))/len(english)
        wps = len(english)/len(sentences)
        metrics.update(flesch_ease_approx=round(206.835-1.015*wps-84.6*spw,1),
                       fk_grade_approx=round(.39*wps+11.8*spw-15.59,1))
    counters = re.findall(r'\b\d+\s*/\s*\d+\s+(?:cards?|questions?|scenarios?|items?)\b',text,re.I)
    # OCR may separate the counter from its label across columns.
    fractions = re.findall(r'\b\d+\s*/\s*\d+\b', text)
    return dict(observed=dict(progress_counters=counters, ratio_candidates=fractions, static_markup=dict(page.counts) if html else None),
                derived=dict(words=total,sentences=len(lengths),paragraphs=len(paragraphs),
                             repeated_markup={k:v for k,v in Counter(page.identities).most_common(20) if v>1},**metrics),
                unknown=['rendered visibility','script-built content'] if html else [],
                notes='Static candidates only. English reading metrics use approximate syllables and sentence boundaries. Verify language, captions, abbreviations and duplicates.')


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('file',type=Path)
    parser.add_argument('--html',action='store_true')
    args=parser.parse_args()
    print(json.dumps(inventory(args.file.read_text(encoding='utf8'),args.html or args.file.suffix.lower() in ('.htm','.html')),indent=2))
