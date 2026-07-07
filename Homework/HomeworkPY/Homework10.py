#==============================================================================
#Problem 1

import numpy as np

start_prices = np.random.uniform(10, 500, 80)
end_prices = np.random.uniform(10, 500, 80)

percentage_change = abs(end_prices - start_prices) * 100 / start_prices
print(f'Percentage change: {percentage_change}')

high_gain_mask = percentage_change > 15
high_gain_count = np.sum(high_gain_mask)
high_gain = end_prices[high_gain_mask]

print(f'Number of high gain stocks: {high_gain_count}')
print(f'High gain stocks: {high_gain}')

#==============================================================================
#Problem 2

id_list = np.random.randint(1, 100, 100)
wait_time = np.random.randint(1, 300, 100)

wait_time_argsorted = np.argsort(wait_time)[::-1]
id_list_sorted = id_list[wait_time_argsorted]

print(f'Top 10 most urgent patients: {id_list_sorted[:10]}')

#==============================================================================
#Problem 3

moisture_readings = np.random.uniform(0, 100, 120)

nan_indices = np.random.choice(100, 20, replace=False)
moisture_readings[nan_indices] = np.nan

avg_moisture = np.nanmean(moisture_readings)
print(f'Average moisture level is: {avg_moisture}')

moisture_readings[np.isnan(moisture_readings)] = avg_moisture
print(f'Fixed moisture readings: {moisture_readings}')

#==============================================================================
#Problem 4

user_raiting = np.random.uniform(0.0, 10.0, 500)

top_lowest = np.partition(user_raiting, 5)[:5]
top_highest = np.partition(user_raiting, -5)[-5:]

print(f'Top 5 lowest rated films: {top_lowest}')
print(f'Top 5 highest rated films: {top_highest}')

#==============================================================================
#Problem 5

fuel_usage = np.random.uniform(50, 200, (5, 30))

usage_per_route = np.sum(fuel_usage, axis=1)
print(f'Total fuel used per rounte: {usage_per_route}')

most_expensive_day = np.argmax(fuel_usage, axis=1)
print(f'Most expencive day epr route: {most_expensive_day}')

total_avg =np.average(fuel_usage)
print(f'Daily average fuel usage: {total_avg}')