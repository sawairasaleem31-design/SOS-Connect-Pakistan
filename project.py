import pandas as pd


# ---------------------------------
# LOAD EMERGENCY DATABASE
# ---------------------------------

df = pd.read_csv("emergency_data.csv")


# Remove extra spaces from CSV
df["Province"] = df["Province"].str.strip()
df["Category"] = df["Category"].str.strip()


# ---------------------------------
# TITLE
# ---------------------------------

print("\n========== SOS CONNECT PAKISTAN ==========")
print("Your Personal Emergency Information Directory")
print("==========================================\n")


# ---------------------------------
# SHOW PROVINCES
# ---------------------------------

provinces = df["Province"].unique()


print("Select Your Province:\n")

for index, province in enumerate(provinces, start=1):
    print(f"{index}. {province}")


# ---------------------------------
# USER SELECTS PROVINCE
# ---------------------------------

province_choice = int(input("\nEnter Province Number: "))


selected_province = provinces[province_choice - 1]


print(f"\nSelected Province: {selected_province}")


# ---------------------------------
# FILTER CATEGORIES
# ---------------------------------

province_data = df[
    df["Province"] == selected_province
]


categories = province_data["Category"].unique()


print("\nSelect Emergency Type:\n")


for index, category in enumerate(categories, start=1):
    print(f"{index}. {category}")


# ---------------------------------
# USER SELECTS EMERGENCY
# ---------------------------------

category_choice = int(input("\nEnter Emergency Number: "))


selected_category = categories[category_choice - 1]


# ---------------------------------
# FIND INFORMATION
# ---------------------------------

result = province_data[
    province_data["Category"] == selected_category
]


# ---------------------------------
# DISPLAY RESULT
# ---------------------------------

if len(result) > 0:

    emergency = result.iloc[0]


    print("\n========== EMERGENCY DETAILS ==========")

    print(f"\nEmergency Type: {emergency['Category']}")

    print(f"Department: {emergency['Department']}")

    print(f"Phone Number: {emergency['Phone']}")

    print(f"Priority Level: {emergency['Priority']}")

    print("\nImmediate Steps:")
    print(emergency["Immediate Steps"])

    print("\nSafety Advice:")
    print(emergency["Safety Advice"])


else:

    print("\nNo information found.")


# ---------------------------------
# END MESSAGE
# ---------------------------------

print("\n======================================")
print("Thank you for using SOS Connect Pakistan.")
print("======================================")