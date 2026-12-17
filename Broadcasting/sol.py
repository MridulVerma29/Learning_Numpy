import numpy as np

prices=np.array([100,200,300,4045,500,600,700,800,900])
discount=10
final_prices=prices*(100-discount)/100
print(final_prices)

