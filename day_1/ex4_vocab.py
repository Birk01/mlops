from collections import Counter





class Vocab:

    def __init__(self, texts: list[str], min_freq=1):
        counter = Counter()
        for text in texts:
            counter.update(text.split())
        self._token2id = {"<PAD>": 0, "<UNK>": 1}
        self._id2token = {0: "<PAD>", 1: "<UNK>"}
        for token, freq in counter.items():
            if freq >= min_freq and token not in self._token2id:
                idx = len(self._token2id)
                self._token2id[token] = idx
                self._id2token[idx] = token

    def __len__(self) -> int:
        return len(self._token2id)

    @property
    def vocab_size(self):
        return len(self)

    def __getitem__(self, token: str):
        return (self._token2id.get(token, 1))

    def __contains__(self, token: str) -> bool:
        return token in self._token2id
    def encode(self, text: str) -> list[int]:
        list1 = []
        words = text.split()
        for word in words:
            
            

            list1.append(self[word])

            
        return list1
    
    def decode(self, ids: list[int]) -> str:


        tokens = []
        for idx in ids:
            if idx == 0:
                continue
            tokens.append(self._id2token.get(idx, "<UNK>"))
        return " ".join(tokens)


    
if __name__ == "__main__":
    corpus = [
        "нейросети это круто",
        "я изучаю нейросети",
        "питон лучший язык для нейросетей",
    ]

    v = Vocab(corpus, min_freq=1)
    assert v["<PAD>"] == 0 and v["<UNK>"] == 1
    assert len(v) == 12 and v.vocab_size == 12
    assert "нейросети" in v and "инопланетяне" not in v

    ids = v.encode("я изучаю нейросети и неизвестное_слово")
    assert ids.count(1) == 2, "два неизвестных слова: 'и' и 'неизвестное_слово'"

    decoded = v.decode(ids)
    assert "неизвестное_слово" not in decoded
    assert "<UNK>" in decoded

    # round-trip для известного текста
    known = "нейросети это круто"
    assert v.decode(v.encode(known)) == known

    # PAD игнорируется
    assert v.decode([0, 2, 0, 3]) == v.decode([2, 3])

    # min_freq фильтрация
    v2 = Vocab(corpus, min_freq=2)
    assert len(v2) == 3, "только 'нейросети' + 2 спецтокена"
    assert v2.encode("нейросети это") [0] != 1, "'нейросети' должно быть известно"
    assert v2.encode("это")[0] == 1, "'это' отфильтровано -> UNK"

    print("✅ ex4 ok")