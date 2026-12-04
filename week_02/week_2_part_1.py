# Task 1: Setup & Basic arrays
import numpy as np
from numpy import pi

a = np.array([2, 3, 4])
print(a)
print(a.dtype)

b = np.array([1.2, 3.5, 5.1])
print(b.dtype)

# Diagnostic question: Why can't NumPy mix integers and floats freely?
# Ans: NumPy arrays are homogeneous (all elements share one data type) for
# contiguous memory storage and fast C-level operations.


# Task 2: 2D & explicit types
c = np.array([[1, 2], [3, 4]], dtype=complex)
print(c)

# Explain:
# ndarray: N-dimensional array object in NumPy.
# shape: Tuple showing the size of the array along each dimension.
# dtype: Data type of the elements stored in the array.


# Task 3: Built-in array generators
zeros = np.zeros((3, 4))
ones = np.ones((2, 3), dtype=np.int16)
empty = np.empty((2, 3))
print(zeros)
print(ones)
print(empty)

# Question: Why is empty() dangerous?
# Ans: It does not initialize memory, so it contains arbitrary garbage values
# left over in memory.


# Task 4: arange vs linspace
print(np.arange(10, 30, 5))
print(np.linspace(0, 2, 9))

# Explain:
# floating-point precision: Floating-point step sizes in arange can accumulate
# rounding errors, making the final element count unpredictable.
# why linspace is safer: linspace specifies the exact number of points rather
# than a step size, guaranteeing the start, end, and count.

# Mini-exercise
x = np.linspace(0, 2 * pi, 100)
y = np.sin(x)
print(y[:5])


# Task 5: Elementwise arithmetic
a = np.array([20, 30, 40, 50])
b = np.arange(4)

print(a - b)
print(b ** 2)
print(10 * np.sin(a))

# Concept check: Why does * NOT mean matrix multiplication?
# Ans: In NumPy, * performs elementwise multiplication by default; @ (or np.dot)
# is used for matrix multiplication.


# Task 6: Matrix multiplication
A = np.array([[1, 1], [0, 1]])
B = np.array([[2, 0], [3, 4]])
print(A * B)
print(A @ B)


# Task 7: Axis operations
b = np.arange(12).reshape(3, 4)
print(b)
print(b.sum(axis=0))
print(b.min(axis=1))
print(b.cumsum(axis=1))


# Task 8: Slicing & Boolean masking
a = np.arange(10) ** 3
print(a[2])
print(a[2:5])
print(a[:6:2])
print(a[::-1])
print(a[a > 100])

# Question: How is this better than for loops?
# Ans: Vectorised slicing and masking are shorter, cleaner, and execute in
# compiled C without Python loop overhead.


# Task 9: 2D indexing
def f(x, y):
    return 10 * x + y


b = np.fromfunction(f, (5, 4), dtype=int)
print(b[:, 1])
print(b[1:3, :])


# Task 10: Shape operations
a = np.floor(10 * np.random.random((3, 4)))
print(a.shape)
print(a.ravel())
print(a.reshape(6, 2))
print(a.T)

# Explain:
# view vs copy: A view shares the same underlying data buffer (changes affect
# the original), while a copy allocates new memory.
# reshape with -1: Automatically calculates the missing dimension size from
# the total number of elements.


# Task 11: Stacking & splitting
print(np.vstack((a, a)))
print(np.hstack((a, a)))
print(np.hsplit(a, 2))


# Mini Case Study: Sensor data
sensor = np.array([
    [21.5, 22.1, 21.9],
    [20.9, 21.3, 21.0],
    [22.4, 22.8, 23.0],
])

sensor_means = sensor.mean(axis=1)
sensor_max = sensor.max()
sensor_norm = (sensor - sensor.min()) / (sensor.max() - sensor.min())
above_mean = sensor[sensor > sensor.mean()]

print(sensor_means)
print(sensor_max)
print(sensor_norm)
print(above_mean)


# Challenge
data = np.random.randint(0, 100, size=(10, 5))
col_means = data.mean(axis=0)
zero_centered = data - col_means
gt_one_std = data[data > (col_means + data.std(axis=0))]

print(col_means)
print(zero_centered)
print(gt_one_std)

# Ans: Subtracting column means centers each feature around 0, and boolean
# masking extracts values more than one standard deviation above their column mean.


# Reflection and Discussion
# Why is NumPy essential before pandas?
# Ans: pandas is built on top of NumPy arrays and uses NumPy's vectorised
# operations and dtypes under the hood.
#
# Which operation replaced a loop?
# Ans: Elementwise arithmetic, axis reductions (sum, mean, min), and boolean
# masking all replaced explicit for loops.
#
# How does NumPy help machine learning?
# Ans: It provides fast matrix/vector math, normalisation, and numerical
# array representations required by ML algorithms.
