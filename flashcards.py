import random
class CapitalQuiz:
    def __init__(self):
        self.capitals = {
            'France': 'Paris',
            'Japan': 'Tokyo',
            'India' : 'New Delhi',
            'Brazil': 'Brasilia',
            'Canada' : 'Ottawa' }

def quiz(self):
    while True:
        country, correct_capital = random.choice(list(self.capitals.items()))
        all_capitals = list(self.capitals.values())
        all_capitals.remove(correct_capital)
        wrong_options = random.sample(all_capitals, 2)
        options = wrong_options + [correct_capital]
        random.shuffle(options)
        print(f"\nWhat is the capital of {country}?")
        for idx, opt in enumerate(options, 1):
            print(f"{idx}. {opt}")
        try:
            choice = int(input("Enter the number of your answer: "))
            if options[choice - 1] == correct_capital:
                print("Correct answer!")
            else:
                print(f"Wrong answer! The correct capital is {correct_capital}.")
        except:
            print("Invalid input! Please enter a number.")
        option = input("\nPress 0 to play again or 1 to quit: ").strip()
        if option == '1':
            print("Thanks for playing!")
            break
print("Welcome to the country-Capital Quiz!")
cq = CapitalQuiz()
cq.quiz()