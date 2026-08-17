import random
s=['s','p','r']
S={'r':'Rock','p':'Paper','s':'Scissors'}
print('r = Rock\np = Paper\ns = Scissors\nChoose one')
while True:
    b=random.choice(s)
    a=input('Input : ')
    print(S[b])
    if a==b:
        print('draw')
    else:
        if (a=='r' and b=='p') or (a=='p' and b=='s') or (a=='s' and b=='r'):
            print('You loss')
        elif (a=='r' and b=='s') or (a=='p' and b=='r') or (a=='s' and b=='p'):
            print('You won')
            