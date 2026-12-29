spyconditions = [
    {
        'NAME': 'Condition 1: RSI > 50 and change >20 (Using Previous RSI for Daily)',
        'DAILY_BUY_CHECKS': [
            # Daily RSI condition now uses the shifted RSI (previous day's RSI)
            lambda row: row['PREVIOUS_RSI'] > 50,
            lambda row: row['PREVIOUS_RSI'] < 70,
            lambda row: row['PREVIOUS_3_RSI'] > 50,
            lambda row: row['PREVIOUS_2_RSI'] > 50,
            lambda row: row['ROLLING_SUM_20_PERCENTAGE_CHANGE'] > 20,



        ],
        'MINUTE_BUY_CHECKS': [
            lambda row: row['RSI'] > 20,  # Minute RSI > 30
            lambda row: row['RSI'] < 50,  # Minute RSI > 30

            # lambda row: row['PERCENTAGE_CHANGE'] < 1,   # Minute RSI > 30
        ],
        'DAILY_SELL_CHECKS': [

        ],
        'MINUTE_SELL_CHECKS': [
            lambda row: row['RSI'] > 80,
        ],
        'MIN_DAILY_BUY_CONDITIONS': 5,
        'MIN_MINUTE_BUY_CONDITIONS': 2,
        'MIN_DAILY_SELL_CONDITIONS': 1,
        'MIN_MINUTE_SELL_CONDITIONS': 1
    },


    {
        'NAME': 'Condition 2: RSI > 50 and MACD < -0.2 (Using Previous RSI for Daily)',
        'DAILY_BUY_CHECKS': [
                # Daily RSI condition now uses the shifted RSI (previous day's RSI)
                lambda row: row['PREVIOUS_RSI'] > 20,
                lambda row: row['PREVIOUS_RSI'] < 80,
                lambda row: row['PREVIOUS_3_RSI'] < 40,
                lambda row: row['PREVIOUS_2_RSI'] < 40,
                lambda row: row['ROLLING_SUM_20_PERCENTAGE_CHANGE'] > 5,
                lambda row: row['ROLLING_SUM_20_PERCENTAGE_CHANGE'] < 20,
                # lambda row: row['ROLLING_NOTABS_SUM_2_PERCENTAGE_CHANGE'] < 0,




        ],
        'MINUTE_BUY_CHECKS': [
            lambda row: row['RS I'] > 30,  # Minute RSI > 30
            lambda row: row['RSI'] < 50,  # Minute RSI > 30

            # lambda row: row['PERCENTAGE_CHANGE'] < 1,   # Minute RSI > 30
        ],
        'DAILY_SELL_CHECKS': [

        ],
        'MINUTE_SELL_CHECKS': [
            lambda row: row['RSI'] > 80,
        ],
        'MIN_DAILY_BUY_CONDITIONS': 6,
        'MIN_MINUTE_BUY_CONDITIONS': 2,
        'MIN_DAILY_SELL_CONDITIONS': 1,
        'MIN_MINUTE_SELL_CONDITIONS': 1
    },

    {
        'NAME': 'Condition 1: RSI > 50 and change >20 (Using Previous RSI for Daily)',
        'DAILY_BUY_CHECKS': [
            # Daily RSI condition now uses the shifted RSI (previous day's RSI)
            # lambda row: row['PREVIOUS_RSI'] > 60,
            # lambda row: row['PREVIOUS_RSI'] < 80,
            # lambda row: row['PREVIOUS_3_RSI'] > 60,
            # lambda row: row['PREVIOUS_3_RSI'] < 70,
            # lambda row: row['PREVIOUS_2_RSI'] > 60,
            # lambda row: row['PREVIOUS_2_RSI'] < 70,
            # lambda row: row['ROLLING_SUM_20_PERCENTAGE_CHANGE'] > 10,
            lambda row: row['ROLLING_SUM_20_PERCENTAGE_CHANGE'] > 20,
            # lambda row: row['ROLLING_NOTABS_SUM_20_PERCENTAGE_CHANGE'] > 7,



        ],
        'MINUTE_BUY_CHECKS': [
            lambda row: row['RSI'] > 20,  # Minute RSI > 30
            lambda row: row['RSI'] < 50,  # Minute RSI > 30

            # lambda row: row['PERCENTAGE_CHANGE'] < 1,   # Minute RSI > 30
        ],
        'DAILY_SELL_CHECKS': [

        ],
        'MINUTE_SELL_CHECKS': [
            lambda row: row['RSI'] > 80,
        ],
        'MIN_DAILY_BUY_CONDITIONS': 1,
        'MIN_MINUTE_BUY_CONDITIONS': 2,
        'MIN_DAILY_SELL_CONDITIONS': 1,
        'MIN_MINUTE_SELL_CONDITIONS': 1
    },


]
