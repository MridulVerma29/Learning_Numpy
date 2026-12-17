# .zeros(value)
# .ones(val)
# .one((row,col))
# full(shape,val)
# arange == range
# .eye(size)
import numpy as np
array=np.zeros(5)
print(array)

array1=np.ones((2,3))
print(array1)
print("\n")
array2=np.full((2,4),7)
print(array2)

arr=np.arange(1,10,2)
print(arr)

diagonal_matrix=np.eye(6)
print(diagonal_matrix)