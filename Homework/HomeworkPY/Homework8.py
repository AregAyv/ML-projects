#Problem 1

import numpy as np

data = np.random.randint(20, 45, (4, 5, 2))

average_temp = np.average(data)
print(f'Average temperature acrose 4 days is: {average_temp}')

highest_temp = np.max(data, axis=0)
print(f'Highest temperature recorded across 4 days from each sensor is: {highest_temp}')

variance_average = np.average(np.var(data, axis=0))
print(f'Avegage variance of temperature is: {variance_average}')

#=============================================================================================
#Problem 2

data = np.random.randint(100, 1000, (10, 3))

 
avg_for_product = np.average(data, axis=1).reshape((10,1))
print(f'Average sales of products are: \n {avg_for_product}')

std_for_product = np.std(data, axis=1).reshape((10,1))
print(f'Satndard diviations of products are: \n {std_for_product}')

normalaized_data = (data - avg_for_product) / std_for_product
print(f'Products sales after normalization: \n {normalaized_data}')

avg_for_normalaized = np.floor(np.average(normalaized_data, axis=1))
std_for_normalized = np.std(normalaized_data, axis=1)
print(f'Average sales of products after normalization are: \n {avg_for_normalaized}')
print(f'Satndard diviation of products after normalization are: \n {std_for_normalized}')

#=============================================================================================
#Problem 3

square_coords = np.array([[0, 0], 
                          [0, 1], 
                          [1, 0], 
                          [1, 1]])

shift = np.array([5, 3])
shifted_coords = square_coords + shift
print(f'Square cordinats shifted 5 to the right and 3 up are: {shifted_coords}')

scaled_coords = shifted_coords * 2.5
print(f'Square coordinats sclaed by 2.5 are: {scaled_coords}')

distance = np.sqrt(np.sum(np.power(shifted_coords, 2), axis=1))
print(f'Euclidean distances between square coordiants and (0, 0) are: {distance}')

#=============================================================================================
#Problem 4

rods = np.array([10.1, 9.8, 10.5, 10.0, 9.9, 10.2, 11.0, 9.0, 10.1, 10.0])

rods_mean = np.average(rods)
rods_std = np.std(rods)

mask = np.abs(rods - rods_mean) > (2 * np.std(rods))
print(f'Bool list of which rods are Defective: {mask}')

defective_percentage = (np.sum(mask) / len(rods)) * 100
print(f'percentage of defective rods is: {defective_percentage}')

#=============================================================================================
#Problem 5

grades = np.array([85, 92, 78, 88, 95])
weights = np.array([3, 4, 3, 2, 5])

weighted_avg = np.sum(grades * weights / np.sum(weights))
print(f' Weighted average of grades are: {weighted_avg}')

bonus_grades = grades.copy()
bonus_grades[bonus_grades < 90] += 5
print(f'Bonus grades are: {bonus_grades}')

new_weighted_avg = np.sum(bonus_grades * weights / np.sum(weights))
print(f'Updated weighted average of grades after adding bonus grades are: {new_weighted_avg}')
