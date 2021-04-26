c = [[0 for x in range(0,3)] for i in range(0,3)]                 #Matrix of 3x3 order
for i in range(len(c)):
    for x in c:
        print(x[i], end =' ')
    print()
h=1
y=0
r=0
c[1][1]=1
# 1st move made by the computer
print("Computer:")
for i in range(len(c)):
    for x in c:
        print(x[i], end =' ')
    print()
while h!=0:      #Actually there isn't a use for a condition as there are breaks in the code (an infinite loop)          
    if c[0][0]!=0 and c[0][1]!=0 and c[0][2]!=0 and c[1][0]!=0 and c[1][1]!=0 and c[1][2]!=0 and c[2][0]!=0 and c[2][1]!=0 and c[2][2]!=0:  #USED IN THE
        r=1                                                                                                                                 #CASE OF DRAW
    else:
        r=0
    if r==1:
        break
    m = int(input("Enter your move: "))                               #Player move
    while m>=0:
        if m in range(1,4) and c[m-1][0]== 0:
            c[m-1][0]=2
            break
        elif m in range(4,7) and c[m-4][1]== 0:
            c[m-4][1]=2
            break
        elif m in range(7,10) and c[m-7][2]== 0:
            c[m-7][2]=2
            break
        else:
            print("Invalid number!!!!!!!!")
            m = int(input("Enter your move: "))
    for i in range(len(c)):                                           
        for x in c:
            print(x[i], end =' ')
        print()
    while m>=0:                                                       #Computer move
        a=0
        for i in range(0,3):                                                #COMPUTER MAKING A MOVE TO WIN
            for x in range(0,1):                                            #A) Horizontally
                if c[x][i]== 1 and c[x+1][i]== 1:
                    if c[x+2][i]!= 0:
                        break
                    else:
                        c[x+2][i]=1
                        a=1
                elif c[x+1][i]== 1 and c[x+2][i]== 1:
                    if c[x][i]!= 0:
                        break
                    else:
                        c[x][i]=1
                        a=1
                elif c[x][i]== 1 and c[x+2][i]== 1:
                    if c[x+1][i]!= 0:
                        break
                    else:
                        c[x+1][i]=1
                        a=1
        if a==1:
            break
        a=0
        for x in range(0,3):                                                #B) Vertically                                                                           
            for i in range(0,1):
                if c[x][i]== 1 and c[x][i+1]== 1:
                    if c[x][i+2]!= 0:
                        break
                    else:
                        c[x][i+2]=1
                        a=1
                elif c[x][i+1]== 1 and c[x][i+2]== 1:
                    if c[x][i]!= 0:
                        break
                    else:
                        c[x][i]=1
                        a=1
                elif c[x][i]== 1 and c[x][i+2]== 1:
                    if c[x][i+1]!= 0:
                        break
                    else:
                        c[x][i+1]=1
                        a=1
        if a==1:
            break
        a=0
        for i in range(0,1):                                                #C) Diagonally(From left to right)                                                                                   
            for x in range(0,1):
                if c[x][i]== 1 and c[x+1][i+1]== 1:
                    if c[x+2][i+2]!= 0:
                        break
                    else:
                        c[x+2][i+2]=1
                        a=1
                elif c[x][i]== 1 and c[x+2][i+2]== 1:
                    if c[x+1][i+1]!= 0:
                        break
                    else:
                        c[x+1][i+1]=1
                        a=1
                elif c[x+1][i+1]== 1 and c[x+2][i+2]== 1:
                    if c[x][i]!= 0:
                        break
                    else:
                        c[x][i]=1
                        a=1
        if a== 1:
            break
        a=0
        for i in range(2,3):                                               #D) Diagonally(From right to left)                                                                            
            for x in range(0,1):
                if c[x][i]== 1 and c[x+1][i-1]== 1:
                    if c[x+2][i-2]!= 0:
                        break
                    else:
                        c[x+2][i-2]=1
                        a=1
                elif c[x][i]== 1 and c[x+2][i-2]== 1:
                    if c[x+1][i-1]!= 0:
                        break
                    else:
                        c[x+1][i-1]=1
                        a=1
                elif c[x+1][i-1]== 1 and c[x+2][i-2]== 1:
                    if c[x][i]!= 0:
                        break
                    else:
                        c[x][i]=1
                        a=1
        if a==1:
            break
        for i in range(0,3):                                          # Preventing the player from winning
            for x in range(0,1):
                if c[x][i]== 2 and c[x+1][i]== 2:
                    if c[x+2][i]!= 0:
                        break
                    else:
                        c[x+2][i]=1
                        r=1
                elif c[x+1][i]== 2 and c[x+2][i]== 2:
                    if c[x][i]!= 0:
                        break
                    else:
                        c[x][i]=1
                        r=1
                elif c[x][i]== 2 and c[x+2][i]== 2:
                    if c[x+1][i]!= 0:
                        break
                    else:
                        c[x+1][i]=1
                        r=1
        if r== 1:
            break
        r=0
        for x in range(0,3):                                                                                  
            for i in range(0,1):
                if c[x][i]== 2 and c[x][i+1]== 2:
                    if c[x][i+2]!= 0:
                        break
                    else:
                        c[x][i+2]=1
                        r=1
                elif c[x][i+1]== 2 and c[x][i+2]== 2:
                    if c[x][i]!= 0:
                        break
                    else:
                        c[x][i]=1
                        r=1
                elif c[x][i]== 2 and c[x][i+2]== 2:
                    if c[x][i+1]!= 0:
                        break
                    else:
                        c[x][i+1]=1
                        r=1
        if r== 1:
            break
        if m==1 or m==9:                                                   #Computer making a move based on the value of m i.e. the move made by the user
            if c[0][2]==0:                                                 #Used always for computer's second move 
                c[0][2]=1                                                  
                break
            elif c[2][0]==0:
                c[2][0]=1
                break
        if m==3 or m==7:
            if c[0][0]==0:
                c[0][0]=1
                break
            elif c[2][2]==0:
                c[2][2]=1
                break
        if m==2:
            if c[0][2]==0:
                c[0][2]=1
                break
            elif c[2][2]==0:
                c[2][2]=1
                break
        if m==4:
            if c[2][0]==0:
                c[2][0]=1
                break
            elif c[2][2]==0:
                c[2][2]=1
                break
        if m==6:
            if c[0][0]==0:
                c[0][0]=1
                break
            elif c[0][2]==0:
                c[0][2]=1
                break
        if m==8:
            if c[0][0]==0:
                c[0][0]=1
                break
            elif c[2][0]==0:
                c[2][0]=1
                break
        for i in range(0,3):                                                   #Computer searching for a blank space and then making a move
            r=0
            for x in range(0,3):
                if c[x][i]==0:
                    c[x][i]=1
                    r=1
                    break
            if r==1:
                break
        if r==1:
            break
    print("Computer:")
    for i in range(len(c)):
        for x in c:
            print(x[i], end =' ')
        print()
#Winning condition
    for i in range(0,3):                                          #Horizontally                                         
        for x in range(0,1):
            if c[x][i]== 1 and c[x+1][i]== 1 and c[x+2][i]== 1:
                y=1
    for x in range(0,3):                                          #Vertically
        for i in range(0,1):
            if c[x][i]== 1 and c[x][i+1]== 1 and c[x][i+2]== 1:
                y=1
    for i in range(0,1):                                          #Diagonally(from left to right)
        for x in range(0,1):
            if c[x][i]== 1 and c[x+1][i+1]== 1 and c[x+2][i+2]== 1:
                y=1
    for i in range(2,3):                                          #Diagonally(from right to left)
        for x in range(0,1):
            if c[x][i]== 1 and c[x+1][i-1]== 1 and c[x+2][i-2]== 1:
                y=1
    if y== 1:
        print("Computer won")
        break
if y!=1:                                                                        #FOR DRAW
    print("DRAW")
    
#Didn't add a winning statement for the player as it was of no use
         
