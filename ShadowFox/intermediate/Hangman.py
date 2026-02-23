word = "python"
guessed = ""
chances = 6

while chances > 0:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_"

    print("Word:", display)

    if display == word:
        print("You Won!")
        break

    guess = input("Enter a letter: ")
    guessed += guess

    if guess not in word:
        chances -= 1
        print("Wrong! Chances left:", chances)

if chances == 0:
    print("You Lost! Word was:", word)