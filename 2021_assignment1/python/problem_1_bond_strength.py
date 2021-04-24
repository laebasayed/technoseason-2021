string1 = input("Name 1: ")                 #Entering names
string2 = input("Name 2: ")
string3 = string1  + "bonds" +  string2     #Joining strings
print(string3)
string3=string3.lower()

count = {}                                  #Number of times an alphabet repeated in the string3 
for s in string3:                  
  if s in count:
    count[s] += 1
  else:
    count[s] = 1
    
i=0
sum=0
a = []
d = []
for key in count:                           #Making an array of those numbers
        a.append(count[key])
        sum+=count[key]
print(a)
print(    )

s=[str(i) for i in a]                       #Converting array into an integer and assigning that value to m
c="".join(s)
j=-1
m=int(c)

#Calculating the percentage
while sum>9 and m>100:                      
  for i in a:                               #Adding first and last numbers and adding(appending) those numbers in array d
    d.append(i+a[j])
    j=j-1
    if -j>(len(a)/2):
      if len(a)%2==0:
        break
      else:
        d.append(a[j])
        break
  sum = 0
  a = []
  a= d.copy()
  s=[str(i) for i in a]                     #Again converting the array obtained into an integer
  c="".join(s)
  l=int(c)
  m=l
  while l>0:                                #Adding the digits of the integer obtained
    n=l%10
    sum=sum+n
    l=int(l/10)
  a=[]
  res = [int(x) for x in str(m)]            #Converting the integer back into an array a
  a = res
  d = []
  j = -1
  i=0
if m>100:                                   #If the final integer obtained is greater than 100 then repeat the process one final time and print the percentage                                  
  for i in a:
    d.append(i+a[j])
    j=j-1
    if -j>(len(a)/2):
      if len(a)%2==0:
        break
      else:
        d.append(a[j])
        break
  s=[str(i) for i in d]
  c="".join(s)
  l=int(c)
  print("The bond between", string1, "and", string2, "is", l, "%")
else:                                     #If the final integer obtained is less than 100 then print it
  print("The bond between", string1, "and", string2, "is", m, "%")

#If the names are interchanged then the output would be different as while counting the repetition of the alphabets their order would change

       



