# Import required libraries
# ==========
import numpy as np # linear algebra
import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)
import seaborn as sns # Statistic Visualizer
from sklearn.metrics import roc_curve, auc
from sklearn.preprocessing import label_binarize
import matplotlib.pyplot as plt

# Load the dataset into a DataFrame
df = pd.read_csv("Food Preference Prediction Dataset.csv")


# =========



# Reads responses from CSV file, converting results into dictionaries
profiles = []

with open(
    r"Food Preference Prediction Dataset.csv",
    "r",
    encoding="utf-8-sig"
) as file:
    reader = csv.DictReader(file)

    # Create profile dictionary for each responder, all of them fully anonymous
    for user, row in enumerate(reader, start=1):
        profiles.append({
            "Profile": f"Responder {user}",
            "Sweet": int(row["Sweet"]),
            "Sour": int(row["Sour"]),
            "Spicy": int(row["Spicy"]),
            "Salty": int(row["Salty"]),
            "Bitter": int(row["Bitter"])
            })

# SHOW FIRST TASTE AND SECOND TASTE COMBINATION 

# Print out detailed preference breakdown for each responder
from collections import Counter
combination_counter = Counter()

for profile in profiles:
    # Collect all taste scores
    tastes = {
        "Sweet": profile["Sweet"],
        "Sour": profile["Sour"],
        "Spicy": profile["Spicy"],
        "Salty": profile["Salty"],
        "Bitter": profile["Bitter"]
    }

    # Rank tastes from highest to lowest score
    ranked = sorted(
        tastes.items(),
        key=lambda item: item[1],
        reverse=True
    )

    firsttaste = ranked[0][0]
    secondtaste = ranked[1][0]

    combination_counter[(firsttaste, secondtaste)] += 1



# Displays all taste combinations sorted in descending order
print("\n\033[1m   ➤   Taste Combination Results!\033[0m\n")

for combination, count in sorted(
    combination_counter.items(),
    key=lambda item: item[1],
    reverse=True
):

    # Extract the first and second preferred tastes
    firsttaste = combination[0]
    secondtaste = combination[1]

    # Calculate how many responders chose these combinations
    percentage = (count / len(profiles)) * 100

    print(
        f"   {firsttaste} + {secondtaste}\n"
        f"   ╰┈ Found in \033[1m{count}\033[0m responder(s) "
        f"({percentage:.1f}%)"
    )

# Convert dictionary to DataFrame for graphing
df = pd.DataFrame(
    [(f"{combo[0]} + {combo[1]}", count)
     for combo, count in combination_counter.items()],
    columns=["Combination", "Count"]
)

# Sort combinations from highest to lowest
df = df.sort_values(by="Count", ascending=False)

# Create a bar chart showing the frequency of each taste combination
plt.figure(figsize=(10, 5))
sns.barplot(data=df, x="Combination", y="Count")

plt.title("Taste Preference Combinations")
plt.xlabel("First + Second Taste")
plt.ylabel("Number of Responders")
plt.xticks(rotation=45)

plt.show()

# =========



# Store counts for each taste, for first preference
firsttaste_counter = {
    "Sweet": 0,
    "Sour": 0,
    "Spicy": 0,
    "Salty": 0,
    "Bitter": 0
}

# Second preference
secondtaste_counter = {
    "Sweet": 0,
    "Sour": 0,
    "Spicy": 0,
    "Salty": 0,
    "Bitter": 0
}

# Determine top two preferences from each responder
for profile in profiles:
    # Create a dictionary for the responder
    tastes = {
        "Sweet": profile["Sweet"],
        "Sour": profile["Sour"],
        "Spicy": profile["Spicy"],
        "Salty": profile["Salty"],
        "Bitter": profile["Bitter"]
    }

    # Rank preference from highest to lowest score
    ranked = sorted(
        tastes.items(),
        key=lambda item: item[1],
        reverse=True
    )

    firsttaste = ranked[0][0]
    secondtaste = ranked[1][0]

    # Count both first and second prefered tastes
    firsttaste_counter[firsttaste] += 1
    secondtaste_counter[secondtaste] += 1

# Sort first tastes based on how many responders have the same results
sorted_first = sorted(
    firsttaste_counter.items(),
    key=lambda item: item[1],
    reverse=True
)

# Sort second tastes, the same function as sorted_first
sorted_second = sorted(
    secondtaste_counter.items(),
    key=lambda item: item[1],
    reverse=True
)

# =========



# Seperates first and second taste preference for individual evaluation

# Displays summary statistics for first preferred taste
print("\n\033[1m➤   Most Preferred Taste\033[0m")

# Prints out text showing second preferred taste overall
for taste, count in sorted_first:
    percentage = (count / len(profiles)) * 100
    print(f"{taste}: {count} responders ({percentage:.1f}%)")

# Generates a bar chart showing first preferred taste overall
df = pd.DataFrame(
    list(firsttaste_counter.items()),
    columns=["Taste", "Responders"]
)

df = df.sort_values(by="Responders", ascending=False)

sns.barplot(data=df, x="Taste", y="Responders")

plt.title("Preferred First Taste")
plt.show()

# =========



# Displays summary statistics for second preferred taste
print("\n\033[1m➤   Second Preferred Taste\033[0m")

# Prints out text showing second preferred taste overall
for taste, count in sorted_second:
    percentage = (count / len(profiles)) * 100
    print(f"{taste}: {count} responders ({percentage:.1f}%)")

# Generates a bar chart showing second preferred taste overall
df = pd.DataFrame(
    list(secondtaste_counter.items()),
    columns=["Taste", "Responders"]
)

df = df.sort_values(by="Responders", ascending=False)

sns.barplot(data=df, x="Taste", y="Responders")

plt.title("Preferred Second Taste")
plt.show()

# =========



# Display score and percentage for every taste 
for profile in profiles:
    tastes = {
        "Sweet": profile["Sweet"],
        "Sour": profile["Sour"],
        "Spicy": profile["Spicy"],
        "Salty": profile["Salty"],
        "Bitter": profile["Bitter"]
    }

    ranked = sorted(
        tastes.items(),
        key=lambda item: item[1],
        reverse=True
    )

    firsttaste = ranked[0][0]
    secondtaste = ranked[1][0]

    # Shows every respondant's first and second taste alongside it's percentage
    print(
    f"\n\n\033[1m➤   {profile['Profile']}:\033[0m\n"
    f"\n{profile['Profile']} prefers \033[1m{firsttaste}\033[0m ({(ranked[0][1]/20)*100:.1f}%), "
    f"with \033[1m{secondtaste}\033[0m ({(ranked[1][1]/20)*100:.1f}%) as their second choice!\n"
    )
    print(f"\033[1m##   ➤   {profile['Profile']}'s Full Prediction Results!   ###\033[0m")
    # Display score and percentage for every taste category
    for taste, score in ranked:
        percentage = (score / 20) * 100
        print(f"Chose {taste} {score} times! ({percentage:.1f}%)")