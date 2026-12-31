import numpy as np

# Question 1
a = np.array([10, 20, 30])
b = np.array([40, 50, 60])
print(np.concatenate((a, b)))

# Question 2
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(np.concatenate((a, b)))

# Question 3
a = np.array([10, 20])
b = np.array([30, 40])
c = np.array([50, 60])
print(np.concatenate((a, b, c)))

# Question 4
a = np.array([[1, 2, 3], [4, 5, 6]])
b = np.array([[7, 8, 9], [10, 11, 12]])
print(np.concatenate((a, b), axis=0))

# Question 5
a = np.array([[1, 2, 3], [4, 5, 6]])
b = np.array([[7, 8, 9], [10, 11, 12]])
print(np.concatenate((a, b), axis=1))

# Question 6
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
c = np.concatenate((a, b), axis=0)
print(c)
print(c.shape)
# Axis 0 increases the number of rows.

# Question 7
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
c = np.concatenate((a, b), axis=1)
print(c)
print(c.shape)
# Axis 1 increases the number of columns.

# Question 8
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6, 7], [8, 9, 10]])

try:
    print(np.concatenate((a, b), axis=0))
except ValueError as e:
    print(e)

# Question 9
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print(np.concatenate((a, b), axis=None))

# Question 10
a = np.array([70, 80, 90])
b = np.array([65, 75, 85])
c = np.array([60, 80, 95])
print(np.concatenate((a, b, c)))