import numpy as np
d1=np.array([1,2,3,np.nan,5,np.nan])

cleaned= np.nan_to_num(d1,nan=0)
print(cleaned)