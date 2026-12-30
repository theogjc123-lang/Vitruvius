"""Apply the hand review of the old lessons.  Run: python scripts/review_old_training.py
Reads training/old_sorted/review_1.csv (one verdict for each lesson read) and scripts/mended_lessons.py.
- Lessons marked mended or discard move from keep.jsonl or repair.jsonl to retired.jsonl. Nothing is erased.
- In the lines that stay, sentences with a quotation given to an ancient author without a source are removed.
- Writes the new lessons to training/restored_v1.jsonl.
Run it again after sort_old_training.py, which rebuilds the piles from the original file."""
import csv, json, re
from pathlib import Path
from mended_lessons import MENDED
ROOT = Path(__file__).resolve().parent.parent
OLD = ROOT / 'training/old_sorted'
# "As the Roman philosopher Cicero noted, 'The budget must be balanced', and ..." up to the end of that sentence
QUOTATION = re.compile(r"\s*\bAs (?:the |Julius |Vitruvius |Plutarch )[^.\n]{0,100}?(?:demonstrated|said|wrote|noted|observed|meant|emphasized)[^\n]*?'[^\n]*?\.(?=\s|$)")


def main():
    review = list(csv.DictReader(open(OLD / 'review_1.csv', encoding='utf-8')))
    gone = {r['question'] for r in review if r['verdict'] != 'keep'}
    key = lambda l: json.loads(l)['contents'][0]['parts'][0]['text'][:100].replace('\n', ' ')
    read = lambda n: (OLD / n).read_text(encoding='utf-8').splitlines() if (OLD / n).exists() else []
    retired, cut = read('retired.jsonl'), 0
    for pile in ('keep.jsonl', 'repair.jsonl', 'unchecked.jsonl'):
        stay = []
        for l in read(pile):
            if pile != 'unchecked.jsonl' and key(l) in gone:
                if l not in retired: retired.append(l)
                continue
            d = json.loads(l); part = d['contents'][-1]['parts'][0]; new = QUOTATION.sub('', part['text'])
            if new != part['text']: part['text'] = new; l = json.dumps(d, ensure_ascii=False); cut += 1
            stay.append(l)
        (OLD / pile).write_text(''.join(x + '\n' for x in stay), encoding='utf-8'); print(pile, len(stay))
    (OLD / 'retired.jsonl').write_text(''.join(x + '\n' for x in retired), encoding='utf-8')
    (ROOT / 'training/restored_v1.jsonl').write_text(''.join(json.dumps({'contents': [
        {'role': 'user', 'parts': [{'text': q}]}, {'role': 'model', 'parts': [{'text': a.strip()}]}]}, ensure_ascii=False) + '\n' for _, q, a in MENDED), encoding='utf-8')
    print('retired', len(retired), '| quotations removed from', cut, '| restored', len(MENDED))


if __name__ == '__main__': main()
