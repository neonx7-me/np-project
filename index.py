import numpy as np


arr1 = np.array([10, 20, 30, 40])
arr2 = np.array([1, 2, 3, 4])

print("Array 1:", arr1)
print("Array 2:", arr2)


add_result = arr1 + arr2
print("Addition:", add_result)


sub_result = arr1 - arr2
print("Subtraction:", sub_result)


mul_result = arr1 * arr2
print("Multiplication:", mul_result)


div_result = arr1 / arr2
print("Division:", div_result)


dot_result = np.dot(arr1, arr2)
print("Dot Product:", dot_result)


reshaped = np.reshape(arr1, (2, 2))
print("Reshaped Array:\n", reshaped)


print("Mean of arr1:", np.mean(arr1))
print("Standard Deviation of arr2:", np.std(arr2))
print("Max of arr1:", np.max(arr1))
print("Min of arr2:", np.min(arr2))


print("First two elements of arr1:", arr1[:2])

filtered = arr1[arr1 > 20]
print("Elements in arr1 greater than 20:", filtered)