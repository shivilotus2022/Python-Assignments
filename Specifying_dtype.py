import numpy as np

# Question 1
a = np.array([10, 20, 30, 40, 50], dtype=np.float32)
print(a)
print(a.dtype)

# Question 2
a = np.array([5, 10, 15, 20], dtype=np.int32)
print(a)
print(a.dtype)

# Question 3
a = np.array([1, 2, 3], dtype=np.float64)
print(a)
print(a.dtype)

# Question 4
a = np.zeros((2, 3), dtype=np.int32)
print(a)
print(a.dtype)

# Question 5
a = np.ones(5, dtype=np.float32)
print(a)
print(a.dtype)

# Question 6
a = np.array([True, False, True, False], dtype=np.bool_)
print(a)
print(a.dtype)

# Question 7
a = np.array([100, 200, 300], dtype=np.int64)
print(a)
print(a.dtype)

# Question 8
a = np.ones((2, 2), dtype=np.int32)
print(a)
print(a.dtype)

# Question 9
a = np.array([2.5, 5.5, 7.5, 10.5], dtype=np.float64)
print(a)
print(a.dtype)

# Question 10
a = np.array([10, 20, 30], dtype=np.int32)
b = np.array([10, 20, 30], dtype=np.float32)
c = np.array([10, 20, 30], dtype=np.float64)
print(a, a.dtype)
print(b, b.dtype)
print(c, c.dtype)