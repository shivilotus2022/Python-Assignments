import numpy as np

# Question 1
a = np.array([10, 20, 30])
b = np.array([40, 50, 60])
print(np.vstack((a, b)))

# Question 2
a = np.array([10, 20, 30])
b = np.array([40, 50, 60])
print(np.hstack((a, b)))

# Question 3
a = np.array([[1, 2, 3], [4, 5, 6]])
b = np.array([[7, 8, 9], [10, 11, 12]])
print(np.vstack((a, b)))

# Question 4
a = np.array([[1, 2, 3], [4, 5, 6]])
b = np.array([[7, 8, 9], [10, 11, 12]])
print(np.hstack((a, b)))

# Question 5
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
c = np.vstack((a, b))
d = np.hstack((a, b))
print(c.shape)
print(d.shape)

# Question 6
a = np.array([70, 80, 90])
b = np.array([65, 75, 85])
print(np.vstack((a, b)))

# Question 7
age = np.array([[20], [21], [22]])
marks = np.array([[80], [90], [95]])
print(np.hstack((age, marks)))

# Question 8
a = np.array([10, 20, 30])
b = np.array([40, 50, 60])
c = np.array([70, 80, 90])
print(np.vstack((a, b, c)))

# Question 9
a = np.array([10, 20, 30])
b = np.array([40, 50, 60])
c = np.array([70, 80, 90])
print(np.hstack((a, b, c)))

# Question 10
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print(np.vstack((a, b)))
print(np.hstack((a, b)))
