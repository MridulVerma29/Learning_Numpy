import numpy as np

arr = np.array([[1, 2, 3],
                [4, 5, 6]])

print(arr)

new_arr=arr.ravel()
print(new_arr)

print(arr.flatten())