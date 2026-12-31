import numpy as np

# Question 1
a = np.array([10, 20, 30, 40, 50])
b = a.astype(np.float32)
print("Original:", a, a.dtype)
print("Converted:", b, b.dtype)

# Question 2
a = np.array([100, 200, 300, 400])
b = a.astype(np.float64)
print("Original dtype:", a.dtype)
print("Converted dtype:", b.dtype)

# Question 3
a = np.array([10.5, 20.5, 30.5, 40.5])
b = a.astype(np.int32)
print("Original:", a)
print("Converted:", b)

# Question 4
a = np.array([5.8, 10.4, 15.9, 20.2])
b = a.astype(np.int64)
print("Original:", a)
print("Converted:", b)

# Question 5
a = np.array([10, 20, 30, 40], dtype=np.int32)
b = a.astype(np.float32)
print("Before:", a.dtype)
print("After:", b.dtype)

# Question 6
a = np.array([1.25, 2.50, 3.75, 4.25], dtype=np.float64)
b = a.astype(np.float32)
print("Original dtype:", a.dtype)
print("Converted dtype:", b.dtype)

# Question 7
a = np.array([10, 20, 30])
b = a.astype(np.float32)
print("Original dtype after conversion:", a.dtype)
print("Converted dtype:", b.dtype)

# Question 8
a = np.array([7.8, 9.6, 12.4, 15.9])
b = a.astype(np.int32)
print("Original:", a)
print("Converted:", b)
print("Lost info: decimal parts (.8, .6, .4, .9)")

# Question 9
a = np.array([10, 20, 30, 40])
b = a.astype(np.float32)
c = b.astype(np.float64)
d = c.astype(np.int32)
print("Original:", a, a.dtype)
print("float32:", b, b.dtype)
print("float64:", c, c.dtype)
print("int32:", d, d.dtype)

# Question 10
a = np.array([10.75, 20.50, 30.25, 40.90])
b = a.astype(np.int32)
# Integer me decimal value store nahi hoti, isliye point ke baad ka part hat jata hai.
print("Original:", a, a.dtype)
print("Converted:", b, b.dtype)

# Question 11
a = np.array([10, 20, 30, 40, 50])
b = a.astype(np.float32)
print("Original:", a, a.dtype)
print("Converted:", b, b.dtype)

# Question 12
a = np.array([100, 200, 300, 400])
b = a.astype(np.float64)
print("Original dtype:", a.dtype)
print("Converted dtype:", b.dtype)

# Question 13
a = np.array([10.5, 20.5, 30.5, 40.5])
b = a.astype(np.int32)
print("Original:", a)
print("Converted:", b)

# Question 14
a = np.array([5.8, 10.4, 15.9, 20.2])
b = a.astype(np.int64)
print("Original:", a)
print("Converted:", b)

# Question 15
a = np.array([10, 20, 30, 40], dtype=np.int32)
b = a.astype(np.float32)
print("Before:", a.dtype)
print("After:", b.dtype)

# Question 16
a = np.array([1.25, 2.50, 3.75, 4.25], dtype=np.float64)
b = a.astype(np.float32)
print("Original dtype:", a.dtype)
print("Converted dtype:", b.dtype)

# Question 17
a = np.array([10, 20, 30])
b = a.astype(np.float32)
print("Original dtype after conversion:", a.dtype)
print("Converted dtype:", b.dtype)

# Question 18
a = np.array([7.8, 9.6, 12.4, 15.9])
b = a.astype(np.int32)
print("Original:", a)
print("Converted:", b)
print("Lost info: decimal parts (.8, .6, .4, .9)")

# Question 19
a = np.array([10, 20, 30, 40])
b = a.astype(np.float32)
c = b.astype(np.float64)
d = c.astype(np.int32)
print("Original:", a, a.dtype)
print("float32:", b, b.dtype)
print("float64:", c, c.dtype)
print("int32:", d, d.dtype)

# Question 20
a = np.array([10.75, 20.50, 30.25, 40.90])
b = a.astype(np.int32)
# Integer me decimal value store nahi hoti, isliye point ke baad ka part hat jata hai.
print("Original:", a, a.dtype)
print("Converted:", b, b.dtype)