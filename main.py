"""Offline, extractive receptionist prototype. No booking or network side effects."""
import argparse
import json
import re
import sys
from pathlib import Path

FALLBACK = 'I do not have verified information for that. Please ask a team member.'
ALIASES = {'open': 'hours', 'opens': 'hours', 'opening': 'hours',
           'appointment': 'booking', 'appointments': 'booking', 'book': 'booking',
           'reserve': 'booking', 'reservation': 'booking', 'reservations': 'booking',
           'service': 'services'}
STOP = {'what', 'are', 'your', 'the', 'is', 'a', 'i', 'do', 'you', 'can', 'me', 'tell', 'about'}


def tokens(text):
    return {ALIASES.get(w, w) for w in re.findall(r'[a-z]+', text.lower())} - STOP


def validate_documents(documents):
    if not isinstance(documents, list) or not documents:
        raise ValueError('knowledge must be a nonempty list')
    seen = set()
    for doc in documents:
        if not isinstance(doc, dict):
            raise ValueError('knowledge records must be objects')
        for field in ('id', 'text'):
            if not isinstance(doc.get(field), str) or not doc[field].strip():
                raise ValueError(f'knowledge {field} must be a nonempty string')
        if doc['id'] in seen:
            raise ValueError('knowledge ids must be unique')
        seen.add(doc['id'])
        if 'keywords' in doc and (not isinstance(doc['keywords'], list)
                or not doc['keywords'] or any(not isinstance(w, str) or not w.strip() for w in doc['keywords'])):
            raise ValueError('keywords must be a nonempty list of strings')
        if 'escalate' in doc and type(doc['escalate']) is not bool:
            raise ValueError('escalate must be boolean')


def retrieve(question, documents):
    validate_documents(documents)
    if not isinstance(question, str) or not question.strip() or len(question) > 2000:
        raise ValueError('question must contain 1 to 2000 characters')
    query = tokens(question)
    matches = []
    for doc in documents:
        vocabulary = tokens(' '.join(doc.get('keywords', [doc['text']])))
        if query & vocabulary:
            matches.append(doc)
    # Multiple topics require clarification instead of arbitrary ranking.
    return matches[0] if len(matches) == 1 else None


def answer(question, documents, model=None):
    if model is not None:
        raise ValueError('generative answers are not enabled in this extractive milestone')
    doc = retrieve(question, documents)
    if doc is None:
        return dict(answer=FALLBACK, source=None, escalate=True, mode='extractive')
    return dict(answer=doc['text'], source=doc['id'],
                escalate=doc.get('escalate', doc['id'] == 'booking'), mode='extractive')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('question')
    parser.add_argument('--knowledge', type=Path, default=Path(__file__).with_name('knowledge.json'))
    args = parser.parse_args(argv)
    try:
        docs = json.loads(args.knowledge.read_text(encoding='utf-8'))
        result = answer(args.question, docs)
    except (OSError, UnicodeError, json.JSONDecodeError):
        print('error: unable to read a UTF-8 JSON knowledge file', file=sys.stderr)
        return 2
    except ValueError as error:
        print(f'error: {error}', file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
