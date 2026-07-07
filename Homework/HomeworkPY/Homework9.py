#Problem 1

import numpy as np

data = np.random.uniform(150, 200, 60)


changed_count = 0
visited_indexes = set()

while True:
    if changed_count == 10:
        break

    random_index = np.random.randint(0, len(data) - 1)

    if random_index in visited_indexes:
        continue

    data[random_index] =np.nan
    visited_indexes.add(random_index)
    changed_count +=1


print(f'Dataset with 10 nans: {data}')

average_price = np.nanmean(data)
print(f'Average stock price is: {average_price}')

data[np.isnan(data)] = average_price
print(f'Dataset without nan values: {data}')
print(data[:-1])

log_diff = np.log(data[1:] / data[:-1])
print(f'Daily price change is: {log_diff}')

#========================================================================================
#Problem 2

humidity_percents = np.random.randint(0, 101, 100)

danger_zone = humidity_percents < 20

danger_sensors = np.sum(danger_zone)
print(f'Number of danger zones is: {danger_sensors}')

action_plan = np.where(danger_zone, "Activate Sprinkler", "Monitor")

avg_safe = np.average(humidity_percents[~danger_sensors])
print(f'Average humidity in safe zones is: {avg_safe}')

#========================================================================================
#Problem 3

tracker = np.random.randint(-5000, 60000, 50).astype(float)

error_data = (tracker < 0) | (tracker > 30000)
tracker[error_data] = np.nan
print(f'tracker data with no errors: {tracker}')

average_steps = np.nanmean(tracker)
print(f'Average number of steps: {average_steps}')

steps_sum = np.nansum(tracker)
print(f'Total number of steps: {steps_sum}')

max_steps_index =np.nanargmax(tracker)
print(f'index of days with highest step count: {max_steps_index}')

#========================================================================================
#Problem 4

sales = np.random.randint(5, 51, (2, 60))

revenue_per_branch = np.sum(sales, axis=1)
print(revenue_per_branch)

sales_above_40 = (sales[0] > 40) & (sales[1] > 40)
print(f'Minuets where both branches sales are > 40: {sales_above_40}')

simultaneous_sales = np.sum(sales, axis=0)
peak_minute = np.argmax(simultaneous_sales)
print(f'Minute where total sales are highest: {peak_minute}')

first_branch_volatility = np.diff(sales[0])
print(f'First branchs volatility: {first_branch_volatility}')

#========================================================================================
#Problem 5

weights = np.random.randint(1, 50, 80)
distances = np.random.randint(10, 10000, 80)

cost = (weights * 0.5) + (distances * 0.1)

long_distance = distances > 500
cost = np.where(long_distance, cost + 20, cost)
print(f'List of total costs for shipping: {cost}')

costs_std = np.std(cost)
costs_mean =np.average(cost)
print(f'Costs std and mean are: {costs_std}\{costs_mean}')

high_cost = cost > (costs_mean + 1.5 * costs_std)
print(f'Costs that are 1.5 std more that mean cost {cost[high_cost]}')
