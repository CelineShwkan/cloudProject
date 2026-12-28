import unittest
import json
from pathlib import Path
from unittest.mock import patch
import backend as b

class Server(unittest.TestCase):
    def test_postings(self):
        root = Path(__file__).parent
        self.assertEqual(json.loads((root/'index.json').read_text(encoding='utf8')), b.build_index())
        self.assertEqual(len(b.INDEX), 97)
        docs = json.loads((root/'evidence.json').read_text(encoding='utf8'))
        self.assertEqual(len(docs),11)
        for doc in docs:
            self.assertEqual(b.PAPERS[doc['id']-1][0],doc['key'])
        for row in b.INDEX:
            self.assertEqual(set(row), {'term','DocIDs'})
            self.assertEqual(row['DocIDs'],[b.url(d['id']) for d in docs if row['term'] in d['positions']])

    def test_search(self):
        self.assertEqual(b.retrieve('מה גורם לחלודת נענע?'),[5])
        self.assertEqual(b.source_trace('rust','test [1]')['unknown_citations'],[1])
        self.assertEqual(b.retrieve('capital of France'),[])

    def test_external_off(self):
        with patch.object(b.requests,'request') as net:
            with self.assertRaises(ValueError):
                b.firebase([{'source':'adafruit'}])
            with self.assertRaises(ValueError):
                b.generate('rust',[5])
            net.assert_not_called()
