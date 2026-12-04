"""Small, offline mathematical teaching implementations, not production kernels."""
from collections import Counter
import math


def softmax(logits, temperature=1.0):
    if not logits or not math.isfinite(temperature) or temperature <= 0 or not all(math.isfinite(x) for x in logits):
        raise ValueError("finite nonempty logits and positive temperature required")
    peak = max(logits)
    weights = [math.exp((x - peak) / temperature) for x in logits]
    total = sum(weights)
    return [w / total for w in weights]


def cross_entropy(logits, target):
    if not logits or not all(math.isfinite(x) for x in logits) or not 0 <= target < len(logits):
        raise ValueError("invalid logits or target")
    peak = max(logits)
    return (peak - logits[target]) + math.log(sum(math.exp(x - peak) for x in logits))


def cosine(a, b):
    if len(a) != len(b) or not a:
        raise ValueError("equal nonempty dimensions required")
    na, nb = math.hypot(*a), math.hypot(*b)
    if not na or not nb:
        raise ValueError("cosine undefined for zero vector")
    return sum((x / na) * (y / nb) for x, y in zip(a, b))


def merge_pair(tokens, pair):
    result = []
    i = 0
    while i < len(tokens):
        if i + 1 < len(tokens) and tuple(tokens[i:i+2]) == pair:
            result.append(tokens[i] + tokens[i+1])
            i += 2
        else:
            result.append(tokens[i])
            i += 1
    return result


def bpe_train(words, steps):
    """Character-level pedagogical BPE; not byte-level or a provider tokenizer."""
    if steps < 0:
        raise ValueError("negative merge count")
    corpus = [list(word) for word in words]
    merges = []
    for _ in range(steps):
        counts = Counter(pair for tokens in corpus for pair in zip(tokens, tokens[1:]))
        if not counts:
            break
        pair = min(counts, key=lambda p: (-counts[p], p))
        merges.append(pair)
        corpus = [merge_pair(tokens, pair) for tokens in corpus]
    return merges


def bpe_encode(word, merges):
    tokens = list(word)
    for pair in merges:
        tokens = merge_pair(tokens, pair)
    return tokens


def bigram_probs(tokens, context, vocab, alpha=1.0):
    if not vocab or len(set(vocab)) != len(vocab) or alpha <= 0:
        raise ValueError("unique vocabulary and positive smoothing required")
    if any(t not in vocab for t in tokens):
        raise ValueError("tokens outside vocabulary")
    counts = Counter(b for a, b in zip(tokens, tokens[1:]) if a == context)
    denom = sum(counts.values()) + alpha * len(vocab)
    return {t: (counts[t] + alpha) / denom for t in vocab}


def causal_attention(q, k, v):
    """Single head, no batch/projections/position encoding; return outputs and weights."""
    n = len(q)
    if not n or len(k) != n or len(v) != n or not q[0] or not v[0]:
        raise ValueError("nonempty aligned matrices required")
    d, dv = len(q[0]), len(v[0])
    if any(len(row) != d for row in q+k) or any(len(row) != dv for row in v):
        raise ValueError("inconsistent matrix dimensions")
    outputs, weights = [], []
    for i, query in enumerate(q):
        scores = [sum(a*b for a,b in zip(query,key))/math.sqrt(d) for key in k[:i+1]]
        row = softmax(scores) + [0.0] * (n-i-1)
        weights.append(row)
        outputs.append([sum(row[j]*v[j][c] for j in range(n)) for c in range(dv)])
    return outputs, weights


def dpo_loss(policy_chosen, policy_rejected, ref_chosen, ref_rejected, beta=.1):
    if beta <= 0:
        raise ValueError("beta must be positive")
    z = beta * ((policy_chosen-policy_rejected)-(ref_chosen-ref_rejected))
    return max(0, -z) + math.log1p(math.exp(-abs(z)))


def nucleus(probs, p):
    if not probs or not 0 < p <= 1 or any(x < 0 or not math.isfinite(x) for x in probs) or not math.isclose(sum(probs), 1.0):
        raise ValueError("probabilities must sum to one, 0 < p <= 1")
    keep, mass = [], 0.0
    for i in sorted(range(len(probs)), key=lambda i: (-probs[i], i)):
        keep.append(i)
        mass += probs[i]
        if mass >= p:
            break
    return [x / mass if i in keep else 0.0 for i,x in enumerate(probs)]


def kv_cache_bytes(layers, kv_heads, head_dim, tokens, bytes_per_value, batch=1):
    if any(type(x) is not int or x < 1 for x in (layers, kv_heads, head_dim, tokens, bytes_per_value, batch)):
        raise ValueError("positive integer dimensions required")
    return 2 * layers * kv_heads * head_dim * tokens * bytes_per_value * batch


def majority_vote(answers):
    counts = Counter(answers)
    top = counts.most_common(2)
    if not top or (len(top) > 1 and top[0][1] == top[1][1]):
        return None
    return top[0][0]
