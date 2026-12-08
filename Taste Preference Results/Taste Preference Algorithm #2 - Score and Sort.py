# Import required libraries
# ==========
import numpy as np # linear algebra
import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)
import seaborn as sns # Statistic Visualizer
from sklearn.metrics import roc_curve, auc
from sklearn.preprocessing import label_binarize
import matplotlib.pyplot as plt

# Convert CSV 
import csv

# Load the dataset into a DataFrame
df = pd.read_csv("Food Preference Prediction Dataset.csv")

# =========



# Store counts for each taste, for first preference
firsttaste_counter = {
    "Sweet": 0,
    "Sour": 0,
    "Spicy": 0,
    "Salty": 0,
    "Bitter": 0
}
# Store counts for each taste, for second preference
secondtaste_counter = {
    "Sweet": 0,
    "Sour": 0,
    "Spicy": 0,
    "Salty": 0,
    "Bitter": 0
}


# Reads responses from CSV file, converting results into dictionaries
profiles = []

with open(r"Food Preference Prediction Dataset.csv", "r", encoding="utf-8-sig") as file:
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

# Determine top two preferences from each responder
for profile in profiles:
    # RULE 1: Fetch Sweet for first taste preference
    if (
        profile["Sweet"] >= profile["Sour"] and
        profile["Sweet"] >= profile["Spicy"] and
        profile["Sweet"] >= profile["Salty"] and
        profile["Sweet"] >= profile["Bitter"]
    ):
        firsttaste = "Sweet"
        
    # RULE 2: Fetch Sour for first taste preference
    elif (
        profile["Sour"] >= profile["Sweet"] and
        profile["Sour"] >= profile["Spicy"] and
        profile["Sour"] >= profile["Salty"] and
        profile["Sour"] >= profile["Bitter"]
    ):
        firsttaste = "Sour"

    # RULE 3: Fetch Spicy for first taste preference
    elif (
        profile["Spicy"] >= profile["Sweet"] and
        profile["Spicy"] >= profile["Sour"] and
        profile["Spicy"] >= profile["Salty"] and
        profile["Spicy"] >= profile["Bitter"]
    ):
        firsttaste = "Spicy"

    # RULE 4: Fetch Salty for first taste preference
    elif (
        profile["Salty"] >= profile["Sweet"] and
        profile["Salty"] >= profile["Sour"] and
        profile["Salty"] >= profile["Spicy"] and
        profile["Salty"] >= profile["Bitter"]
    ):
        firsttaste = "Salty"

    # RULE 5: Fetch Bitter for first taste preference
    else:
        firsttaste = "Bitter"

    profile["First Taste"] = firsttaste
    firsttaste_counter[firsttaste] += 1




# ========= 
# FOR FETCHING SECOND TASTE PREFERENCE
    
    # RULE 1: IF first taste is sweet - Evaluating second taste preference
    if firsttaste == "Sweet":
    
        if (
            profile["Sour"] >= profile["Spicy"] and
            profile["Sour"] >= profile["Salty"] and
            profile["Sour"] >= profile["Bitter"]
        ):
            secondtaste = "Sour"
    
        elif (
            profile["Spicy"] >= profile["Sour"] and
            profile["Spicy"] >= profile["Salty"] and
            profile["Spicy"] >= profile["Bitter"]
        ):
            secondtaste = "Spicy"
    
        elif (
            profile["Salty"] >= profile["Sour"] and
            profile["Salty"] >= profile["Spicy"] and
            profile["Salty"] >= profile["Bitter"]
        ):
            secondtaste = "Salty"
    
        else:
            secondtaste = "Bitter"
    
    # =========
    
    
    # RULE 2: IF first taste is sour - Evaluating second taste preference
    elif firsttaste == "Sour":
    
        if (
            profile["Sweet"] >= profile["Spicy"] and
            profile["Sweet"] >= profile["Salty"] and
            profile["Sweet"] >= profile["Bitter"]
        ):
            secondtaste = "Sweet"
    
        elif (
            profile["Spicy"] >= profile["Sweet"] and
            profile["Spicy"] >= profile["Salty"] and
            profile["Spicy"] >= profile["Bitter"]
        ):
            secondtaste = "Spicy"
    
        elif (
            profile["Salty"] >= profile["Sweet"] and
            profile["Salty"] >= profile["Spicy"] and
            profile["Salty"] >= profile["Bitter"]
        ):
            secondtaste = "Salty"
    
        else:
            secondtaste = "Bitter"
            
    # =========
    
    # RULE 3: IF first taste is spicy - Evaluating second taste preference
    elif firsttaste == "Spicy":
    
        if (
            profile["Sweet"] >= profile["Sour"] and
            profile["Sweet"] >= profile["Salty"] and
            profile["Sweet"] >= profile["Bitter"]
        ):
            secondtaste = "Sweet"
    
        elif (
            profile["Sour"] >= profile["Sweet"] and
            profile["Sour"] >= profile["Salty"] and
            profile["Sour"] >= profile["Bitter"]
        ):
            secondtaste = "Sour"
    
        elif (
            profile["Salty"] >= profile["Sour"] and
            profile["Salty"] >= profile["Sweet"] and
            profile["Salty"] >= profile["Bitter"]
        ):
            secondtaste = "Salty"
    
        else:
            secondtaste = "Bitter"
    
    # =========
    
    
    # RULE 4: IF first taste is salty - Evaluating second taste preference
    elif firsttaste == "Salty":
    
        if (
            profile["Sweet"] >= profile["Spicy"] and
            profile["Sweet"] >= profile["Sour"] and
            profile["Sweet"] >= profile["Bitter"]
        ):
            secondtaste = "Sweet"
    
        elif (
            profile["Sour"] >= profile["Spicy"] and
            profile["Sour"] >= profile["Sweet"] and
            profile["Sour"] >= profile["Bitter"]
        ):
            secondtaste = "Sour"
    
        elif (
            profile["Spicy"] >= profile["Sweet"] and
            profile["Spicy"] >= profile["Sour"] and
            profile["Spicy"] >= profile["Bitter"]
        ):
            secondtaste = "Spicy"
    
        else:
            secondtaste = "Bitter"
    
    # =========
    
    
    # RULE 5: IF first taste is bitter - Evaluating second taste preference
    elif firsttaste == "Bitter":
    
        if (
            profile["Sweet"] >= profile["Spicy"] and
            profile["Sweet"] >= profile["Sour"] and
            profile["Sweet"] >= profile["Salty"]
        ):
            secondtaste = "Sweet"
    
        elif (
            profile["Sour"] >= profile["Spicy"] and
            profile["Sour"] >= profile["Sweet"] and
            profile["Sour"] >= profile["Salty"]
        ):
            secondtaste = "Sour"
    
        elif (
            profile["Spicy"] >= profile["Sweet"] and
            profile["Spicy"] >= profile["Sour"] and
            profile["Spicy"] >= profile["Salty"]
        ):
            secondtaste = "Spicy"
    
        else:
            secondtaste = "Salty"

        profile["Second Taste"] = secondtaste
        secondtaste_counter[secondtaste] += 1




# =========



# SHOW FIRST TASTE AND SECOND TASTE COMBINATION 

# Print out detailed preference breakdown for each responder
from collections import Counter
combination_counter = Counter()

for profile in profiles:
    combination_counter[
        (
            profile["First Taste"],
            profile["Second Taste"]
        )
    ] += 1



# Displays all taste combinations sorted in descending order
print("\n\033[1m   ➤   Taste Combination Results!\033[0m\n")
for (first_taste, second_taste), count in combination_counter.items():
    percentage = (count / len(profiles)) * 100

    print(
        f"   {first_taste} + {second_taste}\n"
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



print(
    f"Taste Options Available:\n{reader.fieldnames}\n",
)

# Displays summary statistics for first preferred taste
print("\n\033[1m➤   Most Preferred Taste\033[0m")

# Shows every respondant's first and second taste alongside it's percentage
for taste, count in firsttaste_counter.items():
    percentage = (count / len(profiles)) * 100
    
    print(
        f"{count} responders prefer {taste} "
        f"({percentage:.1f}%)"
    )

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

# ========= 
# FOR FETCHING SECOND TASTE PREFERENCE

# Prints out text showing second preferred taste overall
for taste, count in secondtaste_counter.items():
    percentage = (count / len(profiles)) * 100
    
    print(
        f"{count} responders prefer {taste} "
        f"({percentage:.1f}%)"
    )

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



for profile in profiles:
    # Collect all taste scores
    tastes = {
        "Sweet": profile["Sweet"],
        "Sour": profile["Sour"],
        "Spicy": profile["Spicy"],
        "Salty": profile["Salty"],
        "Bitter": profile["Bitter"]
    }

    # Shows every respondant's first taste alongside it's percentage
    print(
        f"\n\n\033[1m➤   {profile['Profile']}:\033[0m\n" 
        f"\n{profile['Profile']} prefers \033[1m{firsttaste}\033[0m, "
        f"with \033[1m{secondtaste}\033[0m as their second choice!\n"
    )