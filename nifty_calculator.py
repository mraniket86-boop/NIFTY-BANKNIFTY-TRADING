
print("===== NIFTY TRADING CALCULATOR =====")

entry = float(input("Enter Entry Price: "))
stoploss = float(input("Enter Stop Loss: "))
target = float(input("Enter Target Price: "))

risk = abs(entry - stoploss)
reward = abs(target - entry)

if risk > 0:
    rr = reward / risk

    print("\n===== RESULT =====")
    print("Risk:", risk)
    print("Reward:", reward)
    print("Risk Reward Ratio: 1:", round(rr, 2))
else:
    print("Stop Loss and Entry cannot be same.")
