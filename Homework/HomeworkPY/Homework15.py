import yfinance as yf
import pandas as pd
import numpy as np

# Downloading Microsoft data
goog = yf.download('MSFT', start='2000-01-01', end='2026-12-31')

goog.columns = [i[0] for i  in goog.columns ]

#Problem 1
monthly_avg = goog['Close'].resample('ME').mean()

max_index = monthly_avg.idxmax()
max_value = monthly_avg.max()

#Problem 2
goog['daily_return'] = (goog['Close'] - goog['Close'].shift(1)) / goog['Close'].shift(1) * 100

greater_than_5_perc = goog[goog['daily_return'] > 0.05]

#Problem 3
data_252_ago = goog.index - pd.Timedelta(365, 'D')
goog_1 = goog.copy()

goog_1['price_252_ago'] = goog_1['Close'].reindex(data_252_ago)
goog_1.dropna(subset='price_252_ago', inplace=True)

#Problem 4

goog_2 = goog.copy()

goog_2 = goog_2.asfreq('h', method='ffill')
goog_2.head(24)

#Problem 5

last_call = goog['Close'].resample('QE').last()
percentage_grow = last_call.pct_change() * 100
percentage_grow_quad = percentage_grow.rolling(window=4, center=True).mean()

#Problem 6
volatility_current = goog['daily_return'].resample('W').std()
volatility_week_ago = volatility_current.shift(1)

doubled_volatility = volatility_current[volatility_current >= 2 * volatility_week_ago]

#Problem 7

avg_50_day = goog['Close'].rolling(window=50, center=True).mean()
avg_200_day = goog['Close'].rolling(window=200, center=True).mean()

ans_7 = avg_50_day[(avg_50_day < avg_200_day.shift(1)) & (avg_50_day > avg_200_day)]

#Problem 8
fridays = goog[goog.index.weekday == 4]

target_dates = fridays.index + pd.Timedelta(days=3)
next_monday_price = goog['Close'].reindex(target_dates, method='bfill')



friday_monday_return = (next_monday_price.values - fridays['Close']) / fridays['Close']



