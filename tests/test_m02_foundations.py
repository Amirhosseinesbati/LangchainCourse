import math
import unittest
from shared.m02_foundations import softmax, cross_entropy, cosine, bpe_train, bpe_encode, bigram_probs, causal_attention, dpo_loss, nucleus, kv_cache_bytes, majority_vote


class FoundationsTests(unittest.TestCase):
    def test_softmax_shift_invariant_and_normalized(self):
        a = softmax([1000, 1001])
        b = softmax([0, 1])
        self.assertAlmostEqual(sum(a), 1)
        for x, y in zip(a, b):
            self.assertAlmostEqual(x, y)

    def test_invalid_temperature(self):
        with self.assertRaises(ValueError):
            softmax([1, 2], temperature=0)

    def test_cross_entropy_matches_negative_log(self):
        self.assertAlmostEqual(cross_entropy([0, 0], 1), math.log(2))

    def test_cosine_orthogonal(self):
        self.assertAlmostEqual(cosine([1, 0], [0, 1]), 0)

    def test_cosine_zero_rejected(self):
        with self.assertRaises(ValueError):
            cosine([0, 0], [1, 1])

    def test_bpe_roundtrip(self):
        merges = bpe_train(["سلام", "سلام", "سلامت"], 3)
        self.assertEqual("".join(bpe_encode("سلامت", merges)), "سلامت")
        self.assertLess(len(bpe_encode("سلام", merges)), len("سلام"))

    def test_bigram_laplace_smoothing(self):
        p = bigram_probs(["a", "b", "a", "b"], "a", ["a", "b"])
        self.assertAlmostEqual(p["a"], .25)
        self.assertAlmostEqual(p["b"], .75)

    def test_attention_cannot_see_future(self):
        result, weights = causal_attention([[1], [1]], [[1], [1]], [[2], [6]])
        self.assertEqual(weights[0], [1.0, 0.0])
        self.assertAlmostEqual(result[0][0], 2)
        self.assertAlmostEqual(result[1][0], 4)

    def test_dpo_reference_equal_is_log_two(self):
        self.assertAlmostEqual(dpo_loss(-1, -2, -1, -2, beta=.1), math.log(2))

    def test_nucleus_keeps_threshold_crossing_token(self):
        p = nucleus([.5, .3, .2], .6)
        self.assertAlmostEqual(p[0], .625)
        self.assertAlmostEqual(p[1], .375)
        self.assertEqual(p[2], 0)

    def test_kv_cache_size(self):
        self.assertEqual(kv_cache_bytes(2, 4, 8, 16, 2, batch=1), 4096)

    def test_majority_tie_abstains(self):
        self.assertIsNone(majority_vote(["a", "b"]))
        self.assertEqual(majority_vote(["a", "b", "a"]), "a")
