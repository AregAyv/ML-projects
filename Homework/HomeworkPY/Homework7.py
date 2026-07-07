#problem 1

import numpy as np

arr = np.full((5, 3), 7)
print(f'Array before changing an element {arr}')

arr[3, 2] = 10
print(f'Array after changing an element {arr}')

print(f'Array is {arr.ndim} dimentional')
print(f'Array has {arr.shape} shape')
print(arr.dtype)

#==============================================================================================
#problem 2

even = np.arange(2, 51, 2)
print(even)

linspace_data = np.linspace(0, 100, 15)
print(linspace_data)

memory_used = even.size * even.itemsize
print(f'Array even containes {even.size} elements')
print(f'Each element of array even takes {even.itemsize} Bytes space')
print(f'Total memory used for even array is {memory_used} Bytes')

#==============================================================================================
#problem 3

data = np.zeros((3, 4, 2))
print(f'Matrixs rank is {data.ndim}')


print(data[0])
# 3 - number of days we did experements, 
# data[0] is (4,2) matrix and it shows all data we got on day 1

print(data[0, 0])
# 4 - reading data we got on that day, (number of readings we did on each day) 
# data[0, 0] is list with len=2 that shows data we got from both seonsors on day 1 from first reading

print(data[0, 0, 0])
# 2 - is a number of sensor we used
#data[0, 0, 0] is results we got on day 1 from sensor 1 from first reading