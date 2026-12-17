import numpy as np
# d1=np.array([1,2,4])

# d2=np.delete(d1,1)
# print(d2)
d3=np.array([[1,2,3],
            [4,5,6]])
d4=np.delete(d3,[1,1],axis=1)
print(d4)