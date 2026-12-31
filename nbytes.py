import numpy as np

# Question 1
a = np.arange(10, dtype=np.int8)
print(a.nbytes)

# Question 2
a = np.arange(10, dtype=np.int32)
print(a.nbytes)

# Question 3
a = np.arange(10, dtype=np.int64)
print(a.nbytes)

# Question 4
a = np.arange(20, dtype=np.float32)
print(a.nbytes)

# Question 5
a = np.arange(20, dtype=np.float64)
print(a.nbytes)

# Question 6
a = np.array([10, 20, 30, 40, 50])
print(a.size)
print(a.itemsize)
print(a.nbytes)

# Question 7
a = np.array([10, 20, 30], dtype=np.int32)
b = np.array([10, 20, 30], dtype=np.int64)
print(a.nbytes)
print(b.nbytes)

# Question 8
a = np.arange(50, dtype=np.int32)
print(a.nbytes)

# Question 9
a = np.arange(100, dtype=np.float64)
print(a.nbytes)

# Question 10
a = np.array([10, 20, 30], dtype=np.int8)
b = np.array([10, 20, 30], dtype=np.int32)
c = np.array([10, 20, 30], dtype=np.int64)
d = np.array([10, 20, 30], dtype=np.float32)
e = np.array([10, 20, 30], dtype=np.float64)

print(a.size, a.itemsize, a.nbytes)
print(b.size, b.itemsize, b.nbytes)
print(c.size, c.itemsize, c.nbytes)
print(d.size, d.itemsize, d.nbytes)
print(e.size, e.itemsize, e.nbytes)