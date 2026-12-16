class MetricsLogger:
    def __init__(self, losses: list[float] = []):
        self._losses = list(losses)

    @property
    def losses(self):
        return list(self._losses)
    @losses.setter
    def losses(self, losses: list[float]):
        raise ValueError("Нельзя менять")

    def add(self, loss):
        self._losses.append(loss)

    def average(self):
        if len(self._losses) == 0:
            return 0.0
        return (sum(self._losses) / len(self._losses))

    def last(self, n):
        if n <= 0:
            raise ValueError("Невалидное значение")
        return self._losses[-n:]
    def __len__(self):
        return len(self._losses)
    def __repr__(self):
        return f"MetricsLogger(n={self.__len__()}, avg={self.average():.3f})"

    
        
if __name__ == "__main__":
    log = MetricsLogger()
    assert len(log) == 0
    assert log.average() == 0.0
    assert log.last(5) == []

    log.add(1.5); log.add(2.0); log.add(1.0)
    assert len(log) == 3
    assert abs(log.average() - 1.5) < 1e-9
    assert log.last(2) == [2.0, 1.0]
    assert log.last(10) == [1.5, 2.0, 1.0]
    assert repr(log) == "MetricsLogger(n=3, avg=1.500)"

    print("✅ ex2 ok")