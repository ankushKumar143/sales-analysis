import pandas as pd

df = pd.read_csv("sales.csv")
# print(df.head(10))


lowest_footfall_day = df["Transaction_ID"].groupby(df["Day"]).count().idxmin()
# print(lowest_footfall_day)


highest_footfall_day = df["Transaction_ID"].groupby(df["Day"]).count().idxmax()
# print(highest_footfall_day)

time_block = pd.to_datetime(df["Time"], format="%H:%M").dt.hour
df["time_block"] = pd.cut(time_block, bins=[9, 13, 17, 20], labels=["morning", "afternoon", "evening"])
# print(df["time_block"].value_counts())
peak_hour = df.groupby("time_block")["Transaction_ID"].count().idxmax()
# print(peak_hour)
lowest_hour = df.groupby("time_block")["Transaction_ID"].count().idxmin()
# print(lowest_hour)
print("lowest footfall day: ",lowest_footfall_day)
print("highest footfall day: ",highest_footfall_day)
print("peak hours: ",peak_hour)
print("lowest hours: ",lowest_hour)
print("total transactions per day: ",df["Transaction_ID"].groupby(df["Day"]).count())
print("avg footfall on weekdays: ",df["Transaction_ID"].groupby(df["Day"]).count().mean().round(2))


suggestions = []
def print_suggestions():
    print("suggestions: ")
    for s in suggestions:
        print(f"- {s}")

while True:
    print("-----------Choices-----------")
    print("1. suggestions for per day")
    print("2. all suggestions")
    print("3. exit")
    choice = int(input("Enter your choice: "))
    if choice == 3:
        break
    match choice:
        case 1:
            suggestions.clear()
            day = input("Enter day: ").strip().capitalize()
            time = input("Enter time: ").strip().capitalize()
            if day in df["Day"].values:
                if day == highest_footfall_day:
                    suggestions.append("give discount on this day")
                elif day == lowest_footfall_day:
                    suggestions.append("close the store")
                else:
                    if time == lowest_hour:
                        suggestions.append("start home delivery service for more transactions")
                        suggestion.append("buy 1 get 1 free")
                    else:
                        suggestions.append("giving discount on this day")
            print_suggestions()

        case 2:
            suggestions.clear()
            suggestions.append("start home delivery service for more transactions and give combo deals like buy 1 get 1 free")
            suggestions.append("close the store on the lowest footfall day")
            suggestions.append("give discount on the highest footfall day")
            print_suggestions()

        case _:
            print("Invalid choice")

