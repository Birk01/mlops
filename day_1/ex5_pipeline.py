from ex4_vocab import Vocab

def make_batch(sentences: list[str], vocab: Vocab) -> list[list[int]]:
    if not sentences:
        return []
    encoded = [vocab.encode(s) for s in sentences]

    max_len = max(len(seq) for seq in encoded)
    return [seq + [0] * (max_len - len(seq)) for seq in encoded]


if __name__ == "__main__":
    corpus = ["один два три", "один", "один два три четыре пять"]
    v = Vocab(corpus)
    batch = make_batch(corpus, v)

    assert all(len(row) == len(batch[0]) for row in batch)
    assert batch[1].count(0) == 4, "вторая строка дополнена четырьмя PAD"
    assert batch[1][-1] == 0

    for sent, row in zip(corpus, batch):
        assert v.decode(row) == sent

    print("✅ ex5 ok")