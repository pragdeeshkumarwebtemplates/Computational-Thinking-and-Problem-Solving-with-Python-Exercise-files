import pandas as pd

data = {
    "Consumer_ID": [101, 102, 103, 104, 105, 106, 106, 107],
    "Consumer_Name": [
        "Arun",
        "Priya",
        "Kumar",
        "Divya",
        "Rahul",
        "Meena",
        "Meena",
        "Suresh",
    ],
    "Area": [
        "Adyar",
        "Velachery",
        "Tambaram",
        "Adyar",
        "Velachery",
        "Tambaram",
        "Tambaram",
        "Adyar",
    ],
    "Units_Consumed": [250, None, 180, 320, None, 210, 210, 280],
    "Bill_Amount": [1250, 900, None, 1600, 1100, None, None, 1400],
    "Billing_Month": [
        "January",
        "January",
        "January",
        "January",
        "February",
        "February",
        "February",
        "February",
    ],
}

df = pd.DataFrame(data)
print(df)

print(df.columns)

print(df.shape)
print(df.shape[0], df.shape[1])

print(df.head(5))
print(df.tail(3))

print(df.dtypes)
print(df.describe(include="all"))

print(df[["Consumer_Name", "Area", "Units_Consumed"]])

print(df[df["Units_Consumed"] > 200])

df.loc[df["Consumer_ID"] == 103, "Units_Consumed"] = 200
print(df)

df["Revised_Bill"] = df["Bill_Amount"] * 1.05
print(df)

new_row = {
    "Consumer_ID": 108,
    "Consumer_Name": "Lakshmi",
    "Area": "Velachery",
    "Units_Consumed": 300,
    "Bill_Amount": 1500,
    "Billing_Month": "February",
    "Revised_Bill": 1500 * 1.05,
}
df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
print(df)

df.loc[df["Consumer_ID"] == 104, "Billing_Month"] = "February"
print(df)

df = df.drop(columns=["Consumer_ID"])
print(df)

print(df["Units_Consumed"].mean())

print(df["Units_Consumed"].median())

print(df["Units_Consumed"].max())
print(df["Units_Consumed"].min())

print(df["Units_Consumed"].sum())

print(df["Bill_Amount"].mean())
print(df["Bill_Amount"].sum())

print(df.isnull())

print(df.isnull().sum())

avg_units = df["Units_Consumed"].mean()
df["Units_Consumed"] = df["Units_Consumed"].fillna(avg_units)
print(df)

df["Bill_Amount"] = df["Bill_Amount"].ffill()
print(df)

df = df.drop_duplicates()
print(df)

grouped_area = df.groupby("Area")
print(type(grouped_area))

print(df.groupby("Area")["Units_Consumed"].mean())

print(df.groupby("Billing_Month")["Units_Consumed"].sum())

print(df.groupby("Area")["Consumer_Name"].count())

area_summary = df.groupby("Area").agg(
    Avg_Units_Consumed=("Units_Consumed", "mean"),
    Max_Units_Consumed=("Units_Consumed", "max"),
    Total_Bill_Amount=("Bill_Amount", "sum"),
)
print(area_summary)
