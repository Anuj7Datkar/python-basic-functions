#building a gusessing game using python conditions and loops

secret_word = "giraffe"
print("HINT - its a animal ")
guess = ""
guess_count = 0
guess_limit = 3
out_of_guesses = False

while guess != secret_word and not(out_of_guesses):
    if guess_count < guess_limit:
        guess = input("Enter guess: ")
        guess_count += 1
    else:
        out_of_guesses = True
if out_of_guesses:
    print("OHH YOU'RE OUT OF GUEESES!")
else:
    print("YOU GUESSED IT RIGHT")