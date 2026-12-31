import numpy as np

# Question 1
a = np.array([1.5, 2.6, 3.7, 4.8, 5.9])
b = a.astype(np.int32)
print(b)

# Question 2
print(a)
print(b)

# Question 3
print(a.dtype)
print(b.dtype)

# Question 4
a = np.array([10, 20, 30], dtype=np.int32)
b = a.astype(np.float64)
print(b)

# Question 5
a = np.array([1.123456789, 2.987654321], dtype=np.float64)
b = a.astype(np.float32)
print(a)
print(b)

# Question 6
a = np.array([10, 20, 30])
b = a.astype(np.float32)
print(b)

# Question 7
a = np.array([100, 200, 300], dtype=np.int64)
b = a.astype(np.int8)
print(a)
print(b)

# Question 8
a = np.array([10.5, 20.7, 30.9])
b = a.astype(np.int32)
print(a)
print(b)


# Question 9
a = np.array([10, 20, 30], dtype=np.int8)
b = np.array([100, 200, 300], dtype=np.int64)
c = b.astype(np.int8)
print(a)
print(b)
print(c)

# Question 10
a = np.array([10.5, 20.7, 30.9])
b = a.astype(np.int32)
print(a)
print(b)


c = np.array([100, 200, 300], dtype=np.int64)
d = c.astype(np.int8)
print(c)
print(d)
