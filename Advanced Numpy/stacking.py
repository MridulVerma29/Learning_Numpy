import numpy as np

d1=np.array([1,2,3])
d2=np.array([4,5,6])

d3=np.vstack((d1,d2))
print(d3)
d4=np.hstack((d1,d2))
print(d4)
