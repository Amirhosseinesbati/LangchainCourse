"""Implement a smoothed next-token distribution."""
from collections import Counter
import math

def train(sequences):
    # TODO: build counts only from adjacent tokens in training sequences.
    raise NotImplementedError

def probabilities(counts, vocab, context):
    # TODO: add-one smoothing; include an unknown token in vocab.
    raise NotImplementedError

def perplexity(counts, vocab, sequences):
    # TODO: mean negative log-likelihood, then exp.
    raise NotImplementedError
