import pandas as pd

def add_signals_v1(df):
    """V1: MA200 Only"""
    df = df.copy()
    df['ma200'] = df['close'].rolling(200).mean()
    df['regime_bull'] = df['close'] > df['ma200']
    df['mom20'] = df['close'] / df['close'].shift(20) - 1
    df['position'] = ((df['mom20'] > 0) & (df['regime_bull'])).astype(int)
    df['position'] = df['position'].shift(1).fillna(0)
    return df

def add_signals_v2(df):
    """V2: MA50 Entry / MA200 Exit - Final Strategy"""
    df = df.copy()
    df['ma50'] = df['close'].rolling(50).mean()
    df['ma200'] = df['close'].rolling(200).mean()
    df['mom20'] = df['close'] / df['close'].shift(20) - 1

    positions = []
    current_pos = 0
    for i in range(len(df)):
        price = df['close'].iloc[i]
        ma50 = df['ma50'].iloc[i]
        ma200 = df['ma200'].iloc[i]
        mom = df['mom20'].iloc[i]
        if pd.isna(ma200) or pd.isna(mom):
            current_pos = 0
        else:
            if current_pos == 0:
                if price > ma50 and mom > 0:
                    current_pos = 1
            else:
                if price < ma200:
                    current_pos = 0
        positions.append(current_pos)

    df['position_v2'] = pd.Series(positions, index=df.index).shift(1).fillna(0)
    return df
