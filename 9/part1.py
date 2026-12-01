import pandas as pd
rainfall = pd.Series(
    [12, 0, 25, 8, 45, 0, 18],
    index=[
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday",
    ],
)
print(rainfall)
print(rainfall.values)
print(rainfall.index)
print(rainfall["Wednesday"])
print(rainfall["Tuesday":"Friday"])
print(rainfall[rainfall > 15])
print(rainfall.sum())
print(rainfall.mean())
print(rainfall.max())
print(rainfall.min())
rainfall_plus_5 = rainfall + 5
print(rainfall_plus_5)
print(rainfall[rainfall == 0])
rainfall.loc["Monday (Next Week)"] = 30
print(rainfall)
rainfall = rainfall.drop("Saturday")
print(rainfall)
print(rainfall.sort_values(ascending=False))
print(rainfall.sort_index())
