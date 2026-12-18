import tempfile, unittest
from pathlib import Path
import research_engine as r
class ResearchTests(unittest.TestCase):
    def test_traceability(self):
        old=r.ROOT
        with tempfile.TemporaryDirectory() as tmp:
            r.ROOT=Path(tmp)
            try:
                r.source("S1","Project","Client","project:brief","1","width","project","used","requirement")
                r.evidence("E1","S1","width","1200 mm","desk")
                self.assertEqual(r.check("C1","width",1200,1180,1,"mm",["E1"],"1")["status"],"FAILED")
                self.assertEqual(r.check("C2","width",1200,1200,1,"mm",[],"1")["status"],"UNVERIFIED")
                self.assertEqual(r.check("C3","width",1200,1200,1,"mm",["E1"],"1")["status"],"PASSED")
                r.report("2")
                self.assertIn("STALE",(r.ROOT/"validation.md").read_text(encoding="utf-8"))
            finally: r.ROOT=old
