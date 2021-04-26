for i in range(0,7):
    print(i+1, end=" ")
j=6
k=6
print( )
c = [[0 for x in range(0,7)] for i in range(0,7)]                 #Making a matrix of 7x7 order
for i in range(len(c)):
    for x in c:
        print(x[i], end =' ')
    print()
r=0
y=0
while(j<7):                                                       #Starting the game
    j=6
    k=6
#Player 1 turn
    m = int(input("Player 1 enter column(1-7): "))                
    while (m==0) or (m>7):
        print("Invalid number!!!!!")
        print("Enter again")
        m = int(input("Player 1 enter column(1-7): "))
    if c[m-1][j]== 0:                                             #Checks for empty space in the column given by the player  
         c[m-1][j]=1
         j=j-1
    else:
        while c[m-1][j] != 0:
            if c[m-1][j-1] == 0:
                c[m-1][j-1]=1
                break
            j=j-1
    for i in range(len(c)):                                       #Printing the matrix after entering the value
        for x in c:
            print(x[i], end =' ')
        print()
#Checking for win
    for i in range(0,7):                                          #Horizontally                                         
        for x in range(0,4):
            if c[x][i]== 1 and c[x+1][i]== 1 and c[x+2][i]== 1 and c[x+3][i]== 1:
                r=1
    for x in range(0,7):                                          #Vertically
        for i in range(0,4):
            if c[x][i]== 1 and c[x][i+1]== 1 and c[x][i+2]== 1 and c[x][i+3]== 1:
                r=1
    for i in range(0,4):                                          #Diagonally(from right to left)
        for x in range(0,4):
            if c[x][i]== 1 and c[x+1][i+1]== 1 and c[x+2][i+2]== 1 and c[x+3][i+3]== 1:
                r=1
    for i in range(3,7):                                          #Diagonally(from left to right)
        for x in range(0,4):
            if c[x][i]== 1 and c[x+1][i-1]== 1 and c[x+2][i-2]== 1 and c[x+3][i-3]== 1:
                r=1
    if r== 1:
        print("Player 1 won")
        break
#Player 2 turn
    n = int(input("Player 2 enter column(1-7): "))
    while (n==0) or (n>7):
        print("Invalid number!!!!!")
        print("Enter again")
        n = int(input("Player 2 enter column(1-7): "))
    if c[n-1][k]== 0:                                             #Checks for empty space in the column given by the player
         c[n-1][k]=2
         k=k-1
    else:
        while c[n-1][k] != 0:
            if c[n-1][k-1] == 0:
                c[n-1][k-1]=2
                break
            k=k-1
    for i in range(len(c)):                                       #Printing the matrix after entering the value
        for x in c:
            print(x[i], end =' ')
        print()
#Checking for win
    for i in range(0,7):                                          #Horizontally 
        for x in range(0,4):         
            if c[x][i]== 2 and c[x+1][i]== 2 and c[x+2][i]== 2 and c[x+3][i]== 2:
                y=1
    for x in range(0,7):                                          #Vertically
        for i in range(0,4):
            if c[x][i]== 2 and c[x][i+1]== 2 and c[x][i+2]== 2 and c[x][i+3]== 2:
                y=1
    for i in range(0,4):                                          #Diagonal 1
        for x in range(0,4):
            if c[x][i]== 2 and c[x+1][i+1]== 2 and c[x+2][i+2]== 2 and c[x+3][i+3]== 2:
                y=1
    for i in range(3,7):                                          #Diagonally 2
        for x in range(0,4):
            if c[x][i]== 2 and c[x+1][i-1]== 2 and c[x+2][i-2]== 2 and c[x+3][i-3]== 2:
                y=1
    if y == 1:
        print("Player 2 won")
        break

