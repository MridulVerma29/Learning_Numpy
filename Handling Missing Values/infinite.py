import numpy as np
d1=np.array([1,2,3,np.inf,5,-np.inf])
print(np.isinf(d1))
print(np.nan_to_num(d1,posinf=1000,neginf=-1000))