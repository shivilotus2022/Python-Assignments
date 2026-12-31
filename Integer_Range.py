import numpy as np

# Question 1
a = np.array([10, 20, 30, 40, 50], dtype=np.int8)
print(a)

# Question 2
b = np.array([100, 200, 300, 400, 500], dtype=np.int16)
print(b)

# Question 3
c = np.array([10, 20, 30, 40, 50], dtype=np.int32)
print(c)

# Question 4
d = np.array([10, 20, 30, 40, 50], dtype=np.int64)
print(d)

# Question 5
print(a.dtype, a.itemsize)
print(b.dtype, b.itemsize)
print(c.dtype, c.itemsize)
print(d.dtype, d.itemsize)

# Question 6
a = np.array([-128, -127, 0, 126, 127], dtype=np.int8)
print(a)

# Question 7
a = np.arange(0, 256, dtype=np.uint8)
print(a)

# Question 8
print(a.dtype)
print(a.itemsize)

# Question 9
a = np.array([10, 20, 30], dtype=np.int8)
b = np.array([10, 20, 30], dtype=np.int16)
print(a.nbytes)
print(b.nbytes)

# Question 10
a = np.array([10, 20, 30], dtype=np.int8)
b = np.array([10, 20, 30], dtype=np.int16)
c = np.array([10, 20, 30], dtype=np.int32)
d = np.array([10, 20, 30], dtype=np.int64)

print(a.itemsize * 8, a.nbytes)
print(np.iinfo(a.dtype).min, np.iinfo(a.dtype).max)

print(b.itemsize * 8, b.nbytes)
print(np.iinfo(b.dtype).min, np.iinfo(b.dtype).max)

print(c.itemsize * 8, c.nbytes)
print(np.iinfo(c.dtype).min, np.iinfo(c.dtype).max)

print(d.itemsize * 8, d.nbytes)
print(np.iinfo(d.dtype).min, np.iinfo(d.dtype).max)
