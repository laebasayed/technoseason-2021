string = input("Enter the text : ")                  #Entering the text
print(string)
word=1
letter=0
sentence=0
for i in string:
    if(i.isalpha()):                                 #Counting the number of letters/alphabets present in the text
        letter+=1
    if(i == ' ' or i == '\n' or i == '\t'):          #Counting the number of words
        word+=1
    if(i == '.' or i == '!' or i == '?' ):           #Counting the number of sentences(which are seperated by '.','!','?')
        sentence+=1
print(letter)
print(word)
print(sentence)
L = (letter/word)*100                                #Finding out the average number of letters per 100 words
S = (sentence/word)*100                              #Finding out the average number of sentences per 100 words
index = 0.0588*L - 0.296*S - 15.8                    #Index
grade = round(index, 0)                              #Grade: Rounding off the index value to the nearest whole number
if grade<1:
    print("below 1")
else:
    print("Grade : ", int(grade),"+")
