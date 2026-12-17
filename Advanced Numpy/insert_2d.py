import numpy as np

data=np.array([[1,2],[3,4]])

data_1=np.insert(data,1,[5,6],axis=0)

print(data_1)

data_2=np.insert(data,1,[5,6],axis=1)
print(data_2)
