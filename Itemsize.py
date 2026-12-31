import numpy as np

# Question 1
a = np.array([10, 20, 30], dtype=np.int8)
print(a.itemsize)

# Question 2
a = np.array([10, 20, 30], dtype=np.int16)
print(a.itemsize)

# Question 3
a = np.array([10, 20, 30], dtype=np.int32)
print(a.itemsize)

# Question 4
a = np.array([10, 20, 30], dtype=np.int64)
print(a.itemsize)

# Question 5
a = np.array([1.5, 2.5, 3.5], dtype=np.float32)
print(a.itemsize)

# Question 6
a = np.array([1.5, 2.5, 3.5], dtype=np.float64)
print(a.itemsize)

# Question 7
a = np.array([10, 20, 30], dtype=np.int8)
b = np.array([10, 20, 30], dtype=np.int16)
c = np.array([10, 20, 30], dtype=np.int32)
d = np.array([10, 20, 30], dtype=np.int64)
print(a.itemsize)
print(b.itemsize)
print(c.itemsize)
print(d.itemsize)

# Question 8
a = np.array([10, 20, 30], dtype=np.int32)
b = np.array([10, 20, 30], dtype=np.int64)
print(a.itemsize)
print(b.itemsize)

# Question 9
a = np.array([10, 20, 30])
print(a.dtype)
print(a.itemsize)
print(a.size)

# Question 10
a = np.array([10, 20, 30], dtype=np.int32)
b = np.array([10, 20, 30, 40, 50], dtype=np.int32)
print(a.itemsize)
print(b.itemsize)
print(a.nbytes)
print(b.nbytes)

