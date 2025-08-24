from random import randint ##library for the "random" function
limit=10
counter=10
tries_number=0
guesses_list=[]
print("Number Guessing Game!")
rightnum=randint(1,100)
while True:
    num=int(input(f"Guess a number between 1 and 100(you have {counter} tries): "))
    guesses_list.append(num)
    tries_number+=1
    counter-=1

    if tries_number<limit and tries_number>0:
        if num > rightnum:
            if num - rightnum <= 10:
                print("your number is slightly higher...you almost is correct, Guess again lower number")
            else:
                print("Too Higher,,,guess a lower number")
        elif num < rightnum:
            if rightnum - num <= 10:
                print("your number is slightly lower...you almost is correct, Guess again higher number")
            else:
                print("Too low,,,guess a higher number")
        else:
            print(f"correct!,The right number is {num}")
            print(f"your tries number is {tries_number} and your guess is:\n {guesses_list}")
            choice=input("You want to play again?(Yes/No)").strip().lower()
            if choice == "yes":
                counter=10
                tries_number=0
                guesses_list.clear()
                continue
            elif choice=="no":
                break
            else:
                print("invalid input")
                break

    else:
        print("Game over...you run out of tries(it was 10 tries)")
        print(f"your tries number is {tries_number} and your guess is:\n {guesses_list}")
        print(f"and the right number is {rightnum}")
        choice_2=input("You want to play again?(Yes/No)").strip().lower()
        if choice_2 == "yes":
            counter = 10
            tries_number = 0
            guesses_list.clear()
            continue
        elif choice_2 == "no":
            break
        else:
            print("invalid input")
            break