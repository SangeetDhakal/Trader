# conditions.py
condition2 = [


    {
        'name': 'Condition 5: 20 EMA vs 50 EMA',
        'buy_checks': [
            lambda row: row['20_day_EMA'] > 1.05 * row['50_day_EMA'],

            lambda row: row['20_day_Vol_MA'] > row['50_day_Vol_MA'],
            lambda row: row['20_above_50_cross_last_10'] == 1,
            lambda row: row['RSI'] < 65
        ],
        'sell_checks': [
            lambda row: row['MACD'] < -0.2
        ],
        'min_buy_conditions': 4,
        'min_sell_conditions': 1
    }
]
