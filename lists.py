mylist = ["banana", "cherry", "apple"]

print(mylist)

mylist2 = [2, "True", 4.9]  # can have any type

item = mylist2[1]

print(item)


for i in mylist2:
    print(i)


if "True" in mylist2:
    print("Yes")
else:
    print("no")


print(len(mylist2))

mylist2.append(1)  # adds an item to the list

print(mylist2)


mylist2.insert(1, "blueberry")  # adds a value to a specific part of the list

print(mylist2)

mylist.pop()


mylist2.remove(1)
print(mylist2)


mylist = [0] * 5

print(mylist)

