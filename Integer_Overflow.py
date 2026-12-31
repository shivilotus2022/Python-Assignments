import numpy as np

# Question 1
a = np.array([123, 124, 125, 126, 127], dtype=np.int8)
print(a)

# Question 2
a = np.array([-128, -127, -126, -125], dtype=np.int8)
print(a)

# Question 3
a = np.array([200, 300, 400], dtype=np.int16)
print(a)

# Question 4
a = np.array([10, 20, 30], dtype=np.int8)
print(a.dtype)
print(a.itemsize)

# Question 5
a = np.array([125, 126, 127], dtype=np.int8)
print(a + 1)

# Question 6
a = np.array([125, 126, 127], dtype=np.int16)
print(a + 1)

# Question 7
print(np.iinfo(np.int8).min)
print(np.iinfo(np.int8).max)
print(np.iinfo(np.int16).min)
print(np.iinfo(np.int16).max)

# Question 8
a = np.array([100, 120], dtype=np.int8)
b = np.array([100, 120], dtype=np.int16)
print(a * 2)
print(b * 2)
# A suitable dtype prevents integer overflow.

# Question 9
a = np.array([200, 300, 400], dtype=np.int32)
print(a * 2)

# Question 10
a = np.array([10, 20, 30], dtype=np.int8)
b = np.array([10, 20, 30], dtype=np.int16)
c = np.array([10, 20, 30], dtype=np.int32)

print(a.itemsize * 8)
print(a.itemsize)
print(np.iinfo(a.dtype).min)
print(np.iinfo(a.dtype).max)

print(b.itemsize * 8)
print(b.itemsize)
print(np.iinfo(b.dtype).min)
print(np.iinfo(b.dtype).max)

print(c.itemsize * 8)
print(c.itemsize)
print(np.iinfo(c.dtype).min)
print(np.iinfo(c.dtype).max)