import unittest
from dashboard import summarize,render
def f(t="added",**kw): return {"rule":"r","type":t,**kw}
class Tests(unittest.TestCase):
    def test_empty(self): self.assertEqual(summarize({"findings":[]})["status"],"no_findings")
    def test_count(self): self.assertEqual(summarize({"findings":[f(),f("changed")]})["total"],2)
    def test_categories(self): self.assertEqual(len(summarize({"findings":[f(t) for t in ("added","removed","changed","unknown")]})["by_type"]),4)
    def test_invalid(self):
        with self.assertRaises(ValueError): summarize({"findings":[f("other")]})
    def test_missing(self):
        with self.assertRaises(ValueError): summarize({})
    def test_escape(self): self.assertIn("&lt;script&gt;",render({"findings":[f(rule="<script>")]}))
    def test_table(self): self.assertIn("destination",render({"findings":[f("unknown",field="destination")]}))
    def test_repeated(self): self.assertEqual(summarize({"findings":[f(),f()]})["by_type"]["added"],2)
