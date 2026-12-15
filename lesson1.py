import numpy as np

a = np.array([1, 2, 3])
X = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

print(X.shape)
print(X.dtype)
print(X.ndim)
print(X.size)

print(a.ndim)
print(a.size)
print(a.dtype)
print(a.shape)

c = np.zeros((2, 3))
print(c)
c1 = np.ones((4, 4))
c2 = np.full((3, 3), 3)
print(c2)

c3 = np.eye(3)
print(c3)
c4 = np.arange(1, 134, 10)
c4 = c4[1:4:2]
print(c4)

c5 = np.linspace(1, 10, 10)
print(c5)

rng = np.random.default_rng()
print(rng.random((1, 1)))
print(rng.normal(0, 1, (3, 3)))
print(rng.integers(0, 10, (5, )))

f = np.array([1, 2, 3, 4, 5])
f_float = f / 2
print(f.dtype)
print(f_float.dtype)
f_float = f_float.astype("int8")
print(f_float.astype(int))
print(f_float.dtype)
bad = np.array(["1", "2", "3"])
norm = bad.astype(float)
print(bad.dtype, "\n", norm.dtype)

X = np.arange(20).reshape(4, 5)
print(X.shape)
print(X.ndim)
print(X.size)
print(X.dtype)

print(X[1, 2])
print(X[:, 1])
print(X[3, :])
print(X[1:, 3])


mask = X > 10
print(mask)
print(X[:, 1])
print('____---------______')
print(X[:, 1])
print('____---------______')
print(X)
print('____---------______')
rows = X[:, 1] > 10
print(rows)

flags = np.where(X>18)
print(flags)

idx = np.where(X==0)
print(idx)
