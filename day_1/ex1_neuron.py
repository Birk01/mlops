class Neuron:


    def __init__(self, weights: list[float], bias: float = 0.0):
        self._weights = list(weights)
        self.bias = bias

    @property
    def weights(self):
        return list(self._weights)

    @weights.setter
    def weights(self, weights):
        raise ValueError("Нельзя изменять")

    def forward(self, x: list[float]) -> float:
        if len(x) != len(self._weights):
            raise ValueError("Не равны")
        dot_product = sum(z * y for z, y in zip(x, self._weights))
        return dot_product + self.bias
    @property 
    def n_params(self) -> int:
        return len(self._weights) + 1



if __name__ == "__main__":
    n = Neuron([0.5, -0.5, 1.0], bias=0.1)
    assert abs(n.forward([1.0, 2.0, 3.0]) - 2.6) < 1e-9
    assert n.n_params == 4
    assert n.weights == [0.5, -0.5, 1.0]

    try:
        n.weights = [1.0, 2.0]
        raise AssertionError("запись weights должна быть запрещена")
    except (AttributeError, ValueError):
        pass

    try:
        n.forward([1.0, 2.0])  # длина не совпадает
        raise AssertionError("ожидался ValueError")
    except ValueError:
        pass

    # Проверка, что property возвращает копию:
    w = n.weights
    w[0] = 999.0
    assert n.weights[0] == 0.5, "внутренние веса не должны меняться извне"

    print("✅ ex1 ok")
