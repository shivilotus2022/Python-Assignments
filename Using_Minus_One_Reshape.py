import numpy as np

# Question 1
a = np.arange(1, 13)
print(a.reshape(3, -1))

# Question 2
a = np.arange(1, 13)
print(a.reshape(-1, 4))

# Question 3
a = np.arange(1, 21)
print(a.reshape(4, -1))

# Question 4
a = np.arange(1, 21)
print(a.reshape(-1, 5))

# Question 5
a = np.arange(1, 25)
print(a.reshape(2, 3, -1))

# Question 6
a = np.arange(1, 25)
print(a.reshape(-1, 4))

# Question 7
a = np.arange(1, 31)
print(a.reshape(-1, 5))

# Question 8
a = np.arange(1, 13)
print(a.reshape(3, 4))
print(a.reshape(3, -1))

# Question 9
a = np.arange(1, 41)
print(a.reshape(-1, 4))

# Question 10
a = np.arange(1, 13)
try:
    print(a.reshape(-1, -1))
except ValueError as e:
    print(e)

print(a.reshape(3, -1))
