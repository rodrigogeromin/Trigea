import unittest
import json
from pathlib import Path
from trigea import validate

class ValidationTests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(len(validate(json.loads(Path("examples/desk.json").read_text()))["parts"]), 3)
    def test_invalid(self):
        for data in ({}, {"schema_version":1,"unit":"mm","parts":[{"id":"a","origin":[0,0,0],"size":[0,1,1]}]}):
            with self.assertRaises(ValueError):
                validate(data)
