"""Small hand-authored routing evaluation; no production accuracy claims."""
import hashlib
import json
from pathlib import Path
from main import answer


def evaluate(cases, documents):
    rows=[]
    for case in cases:
        result=answer(case['question'],documents)
        rows.append(dict(question=case['question'],expected_source=case['source'],
                         actual_source=result['source'],expected_escalation=case['escalate'],
                         actual_escalation=result['escalate'],
                         passed=result['source']==case['source'] and result['escalate']==case['escalate']))
    return dict(synthetic=True,total=len(rows),passed=sum(r['passed'] for r in rows),cases=rows)


if __name__=='__main__':
    root=Path(__file__).parent
    raw=(root/'evaluation/cases.json').read_bytes()
    knowledge=(root/'knowledge.json').read_bytes()
    result=evaluate(json.loads(raw),json.loads(knowledge))
    result.update(cases_sha256=hashlib.sha256(raw).hexdigest(),knowledge_sha256=hashlib.sha256(knowledge).hexdigest())
    print(json.dumps(result,indent=2))
