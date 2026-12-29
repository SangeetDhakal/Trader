# conditions.py
conditions = [

    {
        'name': 'Condition 1: Increase then pullback',
        'buy_checks': [

            lambda row: row['7_day_Vol_MA'].rolling(
                window=5).mean() > 1.05*row['50_day_Vol_MA'],

            lambda row: row['Percentage_Change'].rolling(
                window=2).sum() < -12,
            lambda row: row['Percentage_Change'].rolling(
                window=252).sum() > 20,

            lambda row: row['Percentage_Change'].rolling(
                window=20).sum() > 10,

            lambda row: row['RSI'] > 0,
            lambda row: row['RSI'] < 70,
            lambda row: row['MACD'] > -0.19
        ],
        'sell_checks': [
            lambda row: row['MACD'] < -0.2

        ],
        'min_buy_conditions': 7,
        'min_sell_conditions': 1
    },
    {
        'name': 'Condition 2: Decrease a lot',
        'buy_checks': [

            lambda row: row['7_day_Vol_MA'].rolling(
                window=5).mean() > 1.5 * row['50_day_Vol_MA'],

            lambda row: row['Percentage_Change'].rolling(
                window=2).sum() > 10,

            lambda row: row['Percentage_Change'].rolling(
                window=252).sum() < -10,

            lambda row: row['Percentage_Change'].rolling(
                window=20).sum() < -10,

            lambda row: row['RSI'] > 0,
            lambda row: row['RSI'] < 60,
            lambda row: row['MACD'] > -0.19


        ],
        'sell_checks': [
            lambda row: row['MACD'] < -0.2

        ],
        'min_buy_conditions': 7,
        'min_sell_conditions': 1
    },
    # {
    #     'name': 'Condition 3: Decrease a lot',
    #     'buy_checks': [
    #         # lambda row: row['50_day_MA'] < row['7_day_EMA'],
    #         # lambda row: row['3_day_EMA'] > 1.1*row['20_day_EMA'],
    #         # lambda row: row['7_day_EMA'] > 1.1*row['20_day_EMA'],
    #         # lambda row: row['3_day_MA'] > row['7_day_MA'],
    #         lambda row: row['7_day_Vol_MA'].rolling(
    #             window=5).mean() < 0.7 * row['50_day_Vol_MA'],
    #         # lambda row: row['50_day_VWAP'] > row['Close'],
    #         # lambda row: row['20_day_VWAP'] < row['7_day_VWAP'],
    #         # lambda row: row['DailyChange'] < -12,
    #         # lambda row: row['Percentage_Change'].rolling(
    #         # window=200).sum() < 0,
    #         # lambda row: row['Percentage_Change'].rolling(
    #         #     window=200).sum() > -10,
    #         # lambda row: row['Percentage_Change'].rolling(
    #         # #     window=200).sum() < 30,
    #         lambda row: row['Percentage_Change'].rolling(
    #             window=2).sum() < -15,
    #         # lambda row: row['Percentage_Change'].rolling(
    #         #     window=2).sum() < 25,
    #         lambda row: row['Percentage_Change'].rolling(
    #             window=252).sum() < -15,

    #         lambda row: row['Percentage_Change'].rolling(
    #             window=20).sum() < -15,


    #         # lambda row: row['Percentage_Change'].rolling(
    #         #     window=20).sum() > 5,
    #         # lambda row: row['Percentage_Change'] < 70,
    #         # lambda row: row['Percentage_Change'] > -70,

    #         # lambda row: row['7_day_MA'] > row['Close'],
    #         # lambda row: row['50_day_MA'] > row['Close'],
    #         # lambda row: row['20_day_MA'] > row['Close'],

    #         # lambda row: row['20_above_50_cross_last_10'] == 1,
    #         lambda row: row['RSI'] > 0,
    #         lambda row: row['RSI'] < 40,

    #         # lambda row: row['MACD'] > 0.02
    #     ],
    #     'sell_checks': [
    #         lambda row: row['MACD'] < -0.2

    #     ],
    #     'min_buy_conditions': 6,
    #     'min_sell_conditions': 1
    # },




]
