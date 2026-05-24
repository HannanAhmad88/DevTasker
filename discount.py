import numpy as np
 

a = np.array([[1,2,3],[4,5,6]])
b = np.array([10,20])

print(a + b.reshape(2,1))

