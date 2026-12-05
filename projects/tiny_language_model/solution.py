"""Train a real count-based bigram model and evaluate held-out text."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import random

UNK = "<unk>"


def train(sequences):
    vocab = sorted({UNK} | {t for seq in sequences for t in seq})
    counts = Counter((a, b) for seq in sequences for a, b in zip(seq, seq[1:]))
    return counts, vocab


def probabilities(counts, vocab, context):
    context = context if context in vocab else UNK
    denominator = sum(counts[context, t] + 1 for t in vocab)
    return {t: (counts[context, t] + 1) / denominator for t in vocab}


def perplexity(counts, vocab, sequences):
    losses = []
    for seq in sequences:
        for a, b in zip(seq, seq[1:]):
            p = probabilities(counts, vocab, a)
            losses.append(-math.log(p.get(b, p[UNK])))
    if not losses:
        raise ValueError("evaluation must contain at least one transition")
    return math.exp(sum(losses) / len(losses))


def generate(counts, vocab, start, steps, seed=3):
    rng = random.Random(seed)
    tokens = [start if start in vocab else UNK]
    for _ in range(steps):
        p = probabilities(counts, vocab, tokens[-1])
        tokens.append(rng.choices(list(p), weights=list(p.values()), k=1)[0])
    return tokens


def tokenize_splits(data, method):
    if method == "word":
        return {name: [line.split() for line in lines] for name, lines in data.items()}
    from tokenizers import Tokenizer
    from tokenizers.models import BPE
    from tokenizers.pre_tokenizers import Whitespace
    from tokenizers.trainers import BpeTrainer
    tokenizer = Tokenizer(BPE(unk_token=UNK))
    tokenizer.pre_tokenizer = Whitespace()
    tokenizer.train_from_iterator(data["train"], BpeTrainer(vocab_size=80, special_tokens=[UNK]))
    return {name: [tokenizer.encode(line).tokens for line in lines] for name, lines in data.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tokenizer", choices=["word","bpe"], default="word")
    args = parser.parse_args()
    data = json.loads(Path(__file__).with_name("corpus.json").read_text(encoding="utf-8"))
    splits = tokenize_splits(data,args.tokenizer)
    counts,vocab = train(splits["train"])
    result = {"tokenizer":args.tokenizer, "vocabulary":len(vocab),
              "train_ppl":perplexity(counts,vocab,splits["train"]),
              "dev_ppl":perplexity(counts,vocab,splits["dev"]),
              "test_ppl":perplexity(counts,vocab,splits["test"]),
              "sample":generate(counts,vocab,splits["train"][0][0],8)}
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
