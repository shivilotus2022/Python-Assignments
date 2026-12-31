import numpy as np

# Question 1
a = np.arange(1, 13)
print(a.reshape(3, 4))

# Question 2
a = np.arange(1, 21)
print(a.reshape(4, 5))

# Question 3
a = np.arange(1, 13)
print(a.reshape(2, 6))

# Question 4
a = np.arange(1, 13)
print(a.reshape(4, 3))

# Question 5
a = np.arange(1, 21)
print(a.reshape(5, 4))

# Question 6
a = np.arange(1, 13)
try:
    print(a.reshape(5, 3))
except ValueError as e:
    print(e)

# Question 7
a = np.array([[10, 20, 30], [40, 50, 60]])
print(a.size)
print(a.shape)
print(a.ndim)

# Question 8
a = np.arange(1, 16)
print(a.reshape(3, 5))

# Question 9
a = np.arange(1, 25)
print(a.reshape(4, 6))

# Question 10
a = np.arange(1, 31)
print(a.reshape(5, 6))
print(a.reshape(3, 10))