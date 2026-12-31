import numpy as np

# Question 1
a = np.array([1.5, 2.5, 3.5, 4.5, 5.5])
print(a)

# Question 2
a = np.array([1.5, 2.5, 3.5, 4.5, 5.5], dtype=np.float32)
print(a)

# Question 3
a = np.array([1.5, 2.5, 3.5, 4.5, 5.5], dtype=np.float64)
print(a)

# Question 4
a = np.array([1.5, 2.5, 3.5, 4.5, 5.5], dtype=np.float32)
b = np.array([1.5, 2.5, 3.5, 4.5, 5.5], dtype=np.float64)
print(a)
print(b)

# Question 5
a = np.array([1.5, 2.5, 3.5])
print(a.dtype)

# Question 6
a = np.array([1.123456789, 2.987654321], dtype=np.float32)
b = np.array([1.123456789, 2.987654321], dtype=np.float64)
print(a)
print(b)
# Float64 provides higher precision than float32.

# Question 7
a = np.array([1.5, 2.5, 3.5], dtype=np.float32)
print(a.dtype)
print(a.itemsize)

# Question 8
a = np.array([1.5, 2.5, 3.5], dtype=np.float64)
print(a.dtype)
print(a.itemsize)

# Question 9
a = np.array([1.5, 2.5, 3.5], dtype=np.float32)
b = np.array([1.5, 2.5, 3.5], dtype=np.float64)
print(a.nbytes)
print(b.nbytes)
# Float64 requires twice the memory of float32.

# Question 10
a = np.array([1.123456789, 2.987654321], dtype=np.float32)
b = np.array([1.123456789, 2.987654321], dtype=np.float64)
print(a)
print(a.nbytes)
print(b)
print(b.nbytes)
# Higher precision requires more memory.