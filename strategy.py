def get_signal(prices):
    if len(prices) < 26:
        return 'HOLD'  # za mało danych do analizy

    # Oblicz RSI
    gains = []
    losses = []
    for i in range(1, len(prices)):
        change = prices[i] - prices[i - 1]
        if change > 0:
            gains.append(change)
        else:
            losses.append(abs(change))

    average_gain = sum(gains[-14:]) / 14
    average_loss = sum(losses[-14:]) / 14 if losses[-14:] else 0

    if average_loss == 0:
        rsi = 100
    else:
        rs = average_gain / average_loss
        rsi = 100 - (100 / (1 + rs))

    # Oblicz MACD
    short_ema = sum(prices[-12:]) / 12
    long_ema = sum(prices[-26:]) / 26
    macd = short_ema - long_ema

    # Oblicz średnie kroczące
    sma_20 = sum(prices[-20:]) / 20
    sma_50 = sum(prices[-50:]) / 50 if len(prices) >= 50 else sma_20

    # 🔥 Logika sygnału
    if rsi < 30 and macd > 0 and sma_20 > sma_50:
        return 'BUY'
    elif rsi > 70 and macd < 0 and sma_20 < sma_50:
        return 'SELL'
    else:
        return 'HOLD'