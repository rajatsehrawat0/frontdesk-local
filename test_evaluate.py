import json
from pathlib import Path
import subprocess
import sys
import unittest
from evaluate import evaluate

class EvaluationTests(unittest.TestCase):
    def test_known_gaps_are_visible(self):
        root=Path(__file__).parent
        result=evaluate(json.loads((root/'evaluation/cases.json').read_text()),json.loads((root/'knowledge.json').read_text()))
        self.assertEqual(result['total'],12)
        self.assertEqual(result['passed'],10)
        self.assertEqual([r['question'] for r in result['cases'] if not r['passed']],
                         ['At what time can I visit?','What are your holiday hours?'])
    def test_report_reproduces_exactly(self):
        root=Path(__file__).parent
        result=json.loads(subprocess.check_output([sys.executable,str(root/'evaluate.py')]))
        self.assertEqual(result,json.loads((root/'evaluation/results.json').read_text()))

if __name__=='__main__':unittest.main()
