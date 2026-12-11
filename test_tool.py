# Created and owned by Shoukhin.
import unittest
from tool import compare,score
N=[{"id":"a","weight":1},{"id":"b","weight":3},{"id":"c","weight":1}]
K=[str(i) for i in range(2000)]
class Tests(unittest.TestCase):
    def test_stable_order(self):
        self.assertEqual(compare(N,K[:50],[]),compare(N[::-1],K[:50],[]))
    def test_removal(self):
        r=compare(N,K[:100],["b"])
        self.assertTrue(all(x["before"]==x["after"] or x["before"]=="b" for x in r["assignments"]))
        self.assertEqual(r["moved"],r["before_counts"]["b"])
    def test_weights(self):
        counts=compare(N,K,[])["before_counts"]
        self.assertTrue(1000<counts["b"]<1400)
        self.assertEqual(sum(counts.values()),len(K))
    def test_all_removed(self):
        self.assertIsNone(compare(N,["x"],["a","b","c"])["assignments"][0]["after"])
    def test_empty_keys(self):
        self.assertEqual(compare(N,[],[])["moved"],0)
    def test_score(self):
        self.assertGreater(score("a","bc",1),0)
        self.assertNotEqual(score("a","bc",1),score("ab","c",1))
    def test_invalid(self):
        for args in (([],[],[]),(N,["x","x"],[]),(N,[],["unknown"]),([{"id":"a","weight":True}],[],[]),(N,[],["a","a"])):
            with self.assertRaises(ValueError):compare(*args)
