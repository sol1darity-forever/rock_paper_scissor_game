import random

while True:
    try:
        print('Choose any of the proposed options: \n 1 - Rock \n 2 - Paper \n 3 - Scissors \n')
        choice = int(input('Enter your choice: '))
        while choice > 3 or choice < 1:
            choice = int(input('Please, enter a valid choice: '))
        if choice == 1:
            choice_name = 'Rock'
        elif choice == 2:
            choice_name = 'Paper'
        else:
            choice_name = 'Scissors'

        print('Your choice is', choice_name)
        print('Now, it\'s the computer\'s turn!')
        comp_choice = random.randint(1, 3)

        if comp_choice == 1:
            comp_choice_name = 'Rock'
        elif comp_choice == 2:
            comp_choice_name = 'Paper'
        else:
            comp_choice_name = 'Scissors'
        print('The computer\'s choice is', comp_choice_name)


        if choice == comp_choice:
            result = 'DRAW'
        elif (choice == 1 and comp_choice == 2) or (choice == 2 and comp_choice == 1):
            result = 'Paper'
        elif (choice == 1 and comp_choice == 3) or (choice == 3 and comp_choice == 1):
            result = 'Rock'
        elif (choice == 2 and comp_choice == 3) or (choice == 3 and comp_choice == 2):
            result = 'Scissors'

        if result == 'DRAW':
            print('It\'s a tie!')
        elif result == choice_name:
            print('You won!')
        else:
            print('You lost!')

        ans = input('Do you want to play the game again! (y/n) ').strip().lower()
        if ans == 'n':
            print('Good luck!')
            break
        elif ans == 'y':
            continue
        else:
            print('Invalid input')
            break
    except KeyboardInterrupt:
        print('The game has been finished manually')







