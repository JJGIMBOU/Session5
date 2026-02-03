i=0
while i<10:
    print(i)
    i=i+1
print(i)

for i in range(10): # the whiole thing is with the range
    print(i)

for i in range(0, 100, 7): #multiples of 7 less than 100
    print(i)
#if you don't add a start or an increment, for implicitly puts the start as 0 and the increment of 1

for i in range(15):
    # add code here to print multiples of 7
    print(7*i)

for i in range(1, 11):
    for j in range(1,11):
        print(f"{i} x {j} = {i*j}") # string the f" prints the values of the objects in the {} rather than verbatim
    print()

# for does the initial step of i = 0 and the iterative step of i = i + 1for us. It starts the progression of 0 and the iteration
# while requieres the specific inputs for the iteration

# to get the unique multiplications, the j can have variable:
for i in range(1, 11):
    for j in range(i,11):
        print(f"{i} x {j} = {i*j}") # string the f" prints the values of the objects in the {} rather than verbatim
    print()

#string is just text in quotes
