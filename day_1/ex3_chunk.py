class TextChunk:
    def __init__(self, text):
        self.text = text

    def words(self):
        return self.text.split()

    def __str__(self):
        return self.text

    def __repr__(self):
        if len(self.text) <= 20:
            return f'TextChunk(length={len(self.text)}, preview="{self.text}")'
        preview = self.text[:20] + "..."
        return f'TextChunk(length={len(self.text)}, preview="{preview}")'



    
if __name__ == "__main__":
    short = TextChunk("привет")
    assert str(short) == "привет"
    assert repr(short) == 'TextChunk(length=6, preview="привет")'
    long_text = "Привет, мир! Это очень длинная строка для проверки repr."
    chunk = TextChunk(long_text)
    r = repr(chunk)
    assert r.startswith(f"TextChunk(length={len(long_text)}, preview=\"")
    assert long_text[:20] in r
    assert chunk.words()[:2] == ["Привет,", "мир!"]

    print("✅ ex3 ok")