# Import the dataset and the questions

from FoodTasteDataset import tastecounter, scenarios 
import random # Helps with randomizing questions

def questionnaire():
    print("\n\n\n\n\n\033[1m##   Welcome to the Taste Preference Questionnaire!  ##\033[0m\n")
    print("You'll be answering \033[1m20\033[0m questions relating to your preference in food!")
    print("\033[1m** Input in your answer that best suits you! **\033[0m\n\n")

if __name__ == "__main__":
  questionnaire()

# Randomizes the order of the questions
random.shuffle(scenarios)

# For the questionnaire, a scanerio will be given to the user
for question_num, s in enumerate(scenarios, start = 1):
    print(f"\n\033[1m➤   Question {question_num}/{len(scenarios)}\033[0m")
    # Print the question
    print(s["question"])

    # Print available options
    for letter, [taste, option] in s["options"].items():
        print(f"{letter}. {option}") #indents the options

    # Get and validate user input
    while True:
        user_choice = input(f"\nEnter your preference: ").strip().upper()

        if user_choice in s["options"]:
            taste = s["options"][user_choice][0]
            tastecounter[taste] += (1)
            print(f"\n \033[1mGreat choice!\033[0m\n ➤   You picked \033[1m{user_choice}. {s['options'][user_choice][1]}!\033[0m\n")
            break

        # Invalid input handling
        else:
            print(f"Invalid input, please try again!\n")






#####               CALCULATE ANSWERS BY %               #####
total_questions = len(scenarios)
totalpercentage = {}

# Calculate percentage
for taste, counter in tastecounter.items():
    totalpercentage[taste] = (counter / total_questions) * 100

# Sort taste from highest percentage to lowest
sorted_results = sorted(
    totalpercentage.items(),
    key = lambda item: item[1],
    reverse = True
)

# Get the top two taste based on user input
firsttaste, firstpercentage = sorted_results[0]
secondtaste, secondpercentage = sorted_results[1]



#####               PREDICTION RESULTS               #####

# Display prediction results
print("\n\n\n\n\n\033[1m##   ➤   Prediction Results!   ###\033[0m")

print( #f-literal in necessary to display the curly bracket result, otherwise it'll be treated as literal text.
    f"\nYou prefer \033[1m{firsttaste}\033[0m ({firstpercentage:.1f}%), "
    f"with \033[1m{secondtaste}\033[0m ({secondpercentage:.1f}%) as your second choice!\n"
    )

# Display full ranking    
print("\033[1m##   ➤   Your Full Prediction Results!   ###\033[0m")
for taste, percentage in sorted_results:
    # Show both raw count and percentage
    print(f"Chose {taste} {tastecounter[taste]} times!", f"({percentage:.1f}%)") 

print("\n##   Thank you for taking the Taste Preference Questionnaire!\033[0m\n")