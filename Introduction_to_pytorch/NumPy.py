import numpy as np 
A = np.array ([1,2,3,4]) 
A.dtype #type of what is stored in the array - NOT python types! 
dtype ('int64') 
A.ndim #number of dimensions (axes in numpy speak))  
A.shape #size of the dimensions as a tuple (4,) 
A.reshape((4,1)).shape # a column vector (4, 1)

A = np.array ([1,2,3,4,5,6,7,8,9]) 
A # array([1, 2, 3, 4, 5, 6, 7, 8, 9]) 
b = a.reshape ((3,3))
b # nothing arrives on STDOUT
b * 10 + 4 # Nothing even here