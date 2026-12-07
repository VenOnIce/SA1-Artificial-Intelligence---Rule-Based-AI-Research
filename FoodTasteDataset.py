
tastecounter = { # Set to 0, increases by += 1 based on user_input
    "Sweet" : 0,
    "Sour" : 0,
    "Spicy" : 0, 
    "Salty" : 0, 
    "Bitter" : 0
}


###   How the scenarios listed dictionary will play out!!!   ###
#    while True:
#        user_choice = input(f"\nEnter your preference: ").strip().upper()
#
#        if user_choice in s["options"]:
#            taste = s["options"][user_choice][0]
#            tastecounter[taste] += (1)
#            print(f"\n \033[1mGreat choice!\033[0m\n You picked \033[1m{user_choice}. {s['options'][user_choice][1]}!\033[0m\n")
#            break
#        else:
#            print(f"Invalid input, please try again!\n")


scenarios = [
    {
        "question" : "What is the first thing you pick up early in the morning?", # The scenario/question
        "options" : {"A" : ["Sweet", "Pancakes"],
                     "B" : ["Sour", "Yogurt"],
                     "C" : ["Spicy", "Clove Tea"],
                     "D" : ["Salty", "Bacon"],
                     "E" : ["Bitter", "Coffee"]
                     }, # for options, (sweet, sour, spicy, salty, bitter)
    },
    {
        "question": "You're eating your favourite food, what condiments would you use?",
        "options": {
            "A": ["Sweet", "Sweet Chili Sauce"],
            "B": ["Sour", "Vinegar"],
            "C": ["Spicy", "Hot Sauce"],
            "D": ["Salty", "Table Salt"],
            "E": ["Bitter", "Black Pepper"]
        }
    },
    {
        "question": "In a tea party, which complimentary food and beverage will you choose from the table?",
        "options": {
            "A": ["Sweet", "Egg Tart"],
            "B": ["Sour", "Cucumber Sandwiches"],
            "C": ["Spicy", "Spicy Meat Bread"],
            "D": ["Salty", "Mini Sausage Rolls"],
            "E": ["Bitter", "Green Tea"]
        }
    },
    {
        "question": "You've received a coupon for 1 free item in a Korean BBQ, which option would you choose?",
        "options": {
            "A": ["Sweet", "Honey-glazed Fried Chicken"],
            "B": ["Sour", "Kimchi"],
            "C": ["Spicy", "Tteokbokki"],
            "D": ["Salty", "Edamame"],
            "E": ["Bitter", "Bitter Melon Stir-Fry"]
        }
    },
    {
        "question": "You're invited to a birthday party hosted by your friend, what would you usually eat first?",
        "options": {
            "A": ["Sweet", "Birthday Cake"],
            "B": ["Sour", "Fruit Salad"],
            "C": ["Spicy", "Buffalo Wings"],
            "D": ["Salty", "Hotdog on a Stick"],
            "E": ["Bitter", "Dark Chocolate Brownies"]
        }
    },
    {
        "question": "You're ordering food for yourself, which drink would you order alongside your meal?",
        "options": {
            "A": ["Sweet", "Milkshake"],
            "B": ["Sour", "Lemonade"],
            "C": ["Spicy", "Ginger Beer"],
            "D": ["Salty", "Sports Drink"],
            "E": ["Bitter", "Unsweetened Tea"]
        }
    },
    {
        "question": "Which sauce do you use often?",
        "options": {
            "A": ["Sweet", "BBQ Sauce"],
            "B": ["Sour", "Sweet & Sour Sauce"],
            "C": ["Spicy", "Sriracha"],
            "D": ["Salty", "Gravy"],
            "E": ["Bitter", "Pesto"]
        }
    },
    {
        "question": "For a light snack, what would you usually crave?",
        "options": {
            "A": ["Sweet", "Cookies"],
            "B": ["Sour", "Apple Slices"],
            "C": ["Spicy", "Spicy Chips"],
            "D": ["Salty", "Popcorn"],
            "E": ["Bitter", "Roasted Nut"]
        }
    },
    {
        "question": "In a fruit market, what do you grab first?",
        "options": {
            "A": ["Sweet", "Dates"],
            "B": ["Sour", "Green Apple"],
            "C": ["Spicy", "Papaya Seeds"],
            "D": ["Salty", "Dried Plums"],
            "E": ["Bitter", "Cranberries"]
        }
    },
    {
        "question": "You're picking out a restaurant for you and your friends, which one would you prefer going to?",
        "options": {
            "A": ["Sweet", "Cat Café"],
            "B": ["Sour", "Seafood Restaurant"],
            "C": ["Spicy", "Thai Restaurant"],
            "D": ["Salty", "Steakhouse"],
            "E": ["Bitter", "Vegetarian Restaurant"]
        }
    },
    {
        "question": "Which pizza topping would you choose?",
        "options": {
            "A": ["Sweet", "Pineapple"],
            "B": ["Sour", "Mushrooms"],
            "C": ["Spicy", "Jalapeños"],
            "D": ["Salty", "Pepperoni"],
            "E": ["Bitter", "Olives"]
        }
    },
    {
        "question": "While walking through a street food market, which food would you buy first?",
        "options": {
            "A": ["Sweet", "Churros"],
            "B": ["Sour", "Sliced Mango"],
            "C": ["Spicy", "Tteokbokki"],
            "D": ["Salty", "Takoyaki"],
            "E": ["Bitter", "Walnuts"]
        }
    },
    {
        "question": "You're picking out popcorn for your friends in the cinema, which flavour would you pick?",
        "options": {
            "A": ["Sweet", "Caramel"],
            "B": ["Sour", "Sour Cream"],
            "C": ["Spicy", "Paprika"],
            "D": ["Salty", "Salted"],
            "E": ["Bitter", "Dark Chocolate Popcorn"]
        }
    },
    {
        "question": "At the snack aisle, which chips flavour would you pick?",
        "options": {
            "A": ["Sweet", "Tomato Ketchup"],
            "B": ["Sour", "Salt & Vinegar"],
            "C": ["Spicy", "Hot Chilli"],
            "D": ["Salty", "Salted"],
            "E": ["Bitter", "Black Pepper"]
        }
    },
    {
        "question": "In a café, which baked good would you prefer?",
        "options": {
            "A": ["Sweet", "Pain Au Chocolat"],
            "B": ["Sour", "Sourdough"],
            "C": ["Spicy", "Cinnamon Roll"],
            "D": ["Salty", "Salt Bread"],
            "E": ["Bitter", "Whole-wheat Bread"]
        }
    },
    {
        "question": "You're in a candy store exploring the place, which candy catches your eye?",
        "options": {
            "A": ["Sweet", "Candy Corn"],
            "B": ["Sour", "Rainbow Belts"],
            "C": ["Spicy", "Peppermint"],
            "D": ["Salty", "Salted Caramel Candy"],
            "E": ["Bitter", "Dark Chocolate"]
        }
    },
    {
        "question": "Within these options, which side dish would you add to your main meal?",
        "options": {
            "A": ["Sweet", "Coleslaw"],
            "B": ["Sour", "Pickled Vegetables"],
            "C": ["Spicy", "Jalapeño Poppers"],
            "D": ["Salty", "French Fries"],
            "E": ["Bitter", "Kale Chips"]
        }
    },
    {
        "question": "Which rice would you prefer?",
        "options": {
            "A": ["Sweet", "Mango Sticky Rice"],
            "B": ["Sour", "Tamarind Rice"],
            "C": ["Spicy", "Spiced Rice"],
            "D": ["Salty", "Egg Fried Rice"],
            "E": ["Bitter", "Bitter Gourd Rice"]
        }
    },
    {
        "question": "At your local chicken wings shop, which flavoured wings would you pick?",
        "options": {
            "A": ["Sweet", "Honey BBQ Wings"],
            "B": ["Sour", "Lemon Pepper Wings"],
            "C": ["Spicy", "Buffalo Wings"],
            "D": ["Salty", "Garlic Parmesan Wings"],
            "E": ["Bitter", "Black Pepper Wings"]
        }
    },
    {
        "question": "While checking the menu for a buffet, which of the options will you choose first?",
        "options": {
            "A": ["Sweet", "Tiramisu"],
            "B": ["Sour", "Caesar Salad"],
            "C": ["Spicy", "Chicken Curry"],
            "D": ["Salty", "Fried Chicken"],
            "E": ["Bitter", "Brussels Sprouts"]
        }
    }
]

