import numpy as np

# Question 1
a = np.array([1.5, 2.5, 3.5, 4.5, 5.5], dtype=np.float32)
print(a)

# Question 2
b = np.array([1.5, 2.5, 3.5, 4.5, 5.5], dtype=np.float64)
print(b)

# Question 3
print(a.dtype)
print(b.dtype)

# Question 4
print(a.itemsize)
print(b.itemsize)

# Question 5
a = np.arange(10, dtype=np.float32)
print(a.nbytes)

# Question 6
b = np.arange(10, dtype=np.float64)
print(b.nbytes)

# Question 7
a = np.arange(100, dtype=np.float32)
b = np.arange(100, dtype=np.float64)
print(a.nbytes)
print(b.nbytes)

# Question 8
a = np.array([1.5, 2.5, 3.5], dtype=np.float32)
b = a.astype(np.float64)
print(a.dtype)
print(b.dtype)

# Question 9
a = np.array([1.5, 2.5, 3.5], dtype=np.float64)
b = a.astype(np.float32)
print(a.dtype)
print(b.dtype)

# Question 10
a = np.array([1.123456789, 2.987654321], dtype=np.float32)
b = np.array([1.123456789, 2.987654321], dtype=np.float64)
print(a)
print(a.itemsize)
print(a.nbytes)
print(b)
print(b.itemsize)
print(b.nbytes)
