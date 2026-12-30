"""Apply the hand review of the old lessons.  Run: python scripts/review_old_training.py
Reads training/old_sorted/review_1.csv, review_2.csv and review_3.csv (one verdict for each lesson read) and the new lessons in scripts/mended_lessons*.py.
- Lessons marked mended or discard move from their pile to retired.jsonl. Nothing is erased.
- Lessons marked keep in review_2.csv move from unchecked.jsonl to keep.jsonl.
- In the lines that stay, sentences with a quotation given to an ancient author without a source are removed.
- Writes the new lessons to training/restored_v1.jsonl.
Run it again after sort_old_training.py, which rebuilds the piles from the original file."""
import csv, json, re
from pathlib import Path
from mended_lessons import MENDED
from mended_lessons_2 import MENDED_2
from mended_lessons_3 import MENDED_3
LESSONS = MENDED + MENDED_2 + MENDED_3
START = {2: 60, 3: 100}      # how much of the answer each later review names
ROOT = Path(__file__).resolve().parent.parent
OLD = ROOT / 'training/old_sorted'
# "As the Roman philosopher Cicero noted, 'The budget must be balanced', and ..." up to the end of that sentence
QUOTATION = re.compile(r"\s*\bAs (?:the |Julius |Vitruvius |Plutarch )[^.\n]{0,100}?(?:demonstrated|said|wrote|noted|observed|meant|emphasized)[^\n]*?'[^\n]*?\.(?=\s|$)")


def main():
    table = lambda n: list(csv.DictReader(open(OLD / f'review_{n}.csv', encoding='utf-8')))
    text = lambda l, who, n: json.loads(l)['contents'][who]['parts'][0]['text'][:n].replace('\n', ' ')
    # Some old questions occur twice with different answers, so the later reviews also name the start of the answer.
    first = {r['question'] for r in table(1) if r['verdict'] != 'keep'}
    later = {(n, r['question'], r['answer']): r['verdict'] for n in START for r in table(n)}
    verdict = lambda l: next((v for n, size in START.items() if (v := later.get((n, text(l, 0, 100), text(l, -1, size))))), None)
    read = lambda n: (OLD / n).read_text(encoding='utf-8').splitlines() if (OLD / n).exists() else []
    retired, cut = read('retired.jsonl'), 0
    moving = [l for l in read('unchecked.jsonl') if verdict(l) == 'keep']
    for pile in ('keep.jsonl', 'repair.jsonl', 'unchecked.jsonl'):
        stay = []
        for l in read(pile) + (moving if pile == 'keep.jsonl' else []):
            if pile == 'unchecked.jsonl' and verdict(l) == 'keep': continue
            if verdict(l) in ('mended', 'discard') if pile == 'unchecked.jsonl' else text(l, 0, 100) in first:
                if l not in retired: retired.append(l)
                continue
            d = json.loads(l); part = d['contents'][-1]['parts'][0]; new = QUOTATION.sub('', part['text'])
            if new != part['text']: part['text'] = new; l = json.dumps(d, ensure_ascii=False); cut += 1
            stay.append(l)
        (OLD / pile).write_text(''.join(x + '\n' for x in stay), encoding='utf-8'); print(pile, len(stay))
    (OLD / 'retired.jsonl').write_text(''.join(x + '\n' for x in retired), encoding='utf-8')
    (ROOT / 'training/restored_v1.jsonl').write_text(''.join(json.dumps({'contents': [
        {'role': 'user', 'parts': [{'text': q}]}, {'role': 'model', 'parts': [{'text': a.strip()}]}]}, ensure_ascii=False) + '\n' for _, q, a in LESSONS), encoding='utf-8')
    print('retired', len(retired), '| quotations removed from', cut, '| restored', len(LESSONS))


if __name__ == '__main__': main()
