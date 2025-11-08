with open('Cold.txt','w') as file:
    file.write("Hi! I am Penguin and I am 1 yr old.\nHello everyone.\nWelcome to Antartica")

with open('Cold.txt','r')as file:
    data = file.readlines()
    print(data)
    print("Words in this file are....")
    for line in data:
      word = line.split()
      print(word)

new_file = open('New_File.txt','x')
new_file.close

import os
print("Checking if my_file exisits or not....")
if os.path.exists("my_file.txt"):
    os.remove("my_file.txt")
else:
    print("The file doesn't exist!")

my_file = open("my_file.txt","w")
my_file.write("Hi! I am Penguin and I am 1 yr old,")
my_file.close()

os.remove('Cold.txt')

os.rmdir('Folder')