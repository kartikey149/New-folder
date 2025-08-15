import random


print(''' Choose your options:
          1. Rock
          2. Paper
          3. Scissor
      ''')
pcchoice=['rock','paper','scissor']
randomval=random.choice(pcchoice)
a={1:'rock',2:'paper',3:'scissor'}

inputuser=''
while True:
    try:
        user_choice_num=int(input("enter your choice:"))
        if user_choice_num in a:
            inputuser=a[user_choice_num]
            break
        else:
            print("Enter valid choice")
    except ValueError:
        print("invalid input ")




def game():
    a={1:'rock',2:'paper',3:'scissor'}
    if inputuser==a[1] and randomval=='rock':
        print(f'Your choice is {inputuser} and computer choice is {pcchoice[0]} so it is draw')
    elif inputuser==a[1] and randomval=='paper':
        print(f'Your choice is {inputuser} and computer choice is {pcchoice[1]} Congratulations You  Win ')
    elif inputuser==a[1] and randomval=='scissor':
        print(f'Your choice is {inputuser} and computer choice is {pcchoice[2]} You lose Better luck next time')
    elif inputuser==a[2] and randomval=='rock':
        print(f'Your choice is {inputuser} and computer choice is {pcchoice[0]} Congratulations You  Win')
    elif inputuser==a[2] and randomval=='paper':
        print(f'Your choice is {inputuser} and computer choice is {pcchoice[1]} so it is draw')
    elif inputuser==a[2] and randomval=='scissor':
        print(f'Your choice is {inputuser} and computer choice is {pcchoice[2]} You lose Better luck next time')
    elif inputuser==a[3] and randomval=='rock':
        print(f'Your choice is {inputuser} and computer choice is {pcchoice[0]} You lose Better luck next time')
    elif inputuser==a[3] and randomval=='paper':
        print(f'Your choice is {inputuser} and computer choice is {pcchoice[1]} Congratulations You  win ')
    elif inputuser==a[3] and randomval=='scissor':
        print(f'Your choice is {inputuser} and computer choice is {pcchoice[2]} so it is draw')
    else:
        print("enter valid choice")


game()