#24331A05E3
#to generate 20 random numbers in the range of 1 to100 and write to a file.
import random as rand
with open("file.txt", "w") as file:
    for i in range(20):
        num = rand.randint(1, 100)
        file.write(str(num) + " ")
print("20 random numbers generated and written to they are: ")
file=open("file.txt","r")
print(file.read(), end=" ")
