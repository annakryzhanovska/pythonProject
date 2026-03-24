fruits = ['apple', 'banana', 'cherry']
print(len(fruits))

my_list1 =[1, 2, 3]
my_list2 =[1, 3, 3]
my_list3 =[1, 2, 3]
print(my_list3 == my_list2)
print(bool(my_list1))

print('banana' in fruits) # we check whether the element is contained in the list
print('watermelon' in fruits)

#we can create lists from words
word = 'hello'
mList = list(word)
print(mList)

#we can add lists
print(my_list3 + my_list2)

# method append
fruits.append('watermelon')
print(fruits)


#we can change lists
my_string = 'hello world'
new_string = my_string.replace('world', 'python')
print(my_string)
print(new_string)


#method pop
fruit_list = ['apple', 'banana', 'cherry']
fruit = fruit_list.pop() # so here we can find the deleted element
print(fruit)

# method extend
fruits2 = ['fig', 'grape']
fruit_list.extend(fruits2)
print(fruit_list)

# now we will reverse lists - it will start with the last one and end with the first one
fruit_list.reverse()
print(fruit_list)

#sorted list
list = [1,5,9,8,4,6,1,2]
list.sort()
print(list)

# if we wanna make it from the last one to the first one we need to make:
list.sort(reverse= True)
print(list)


#method split - if we get a string and we make of it a list
string1= 'My name is Anna'
list1 = string1.split(' ')
print(list1)
string2 = string1[::-1]
print(string2)
#max, min element
list2 = [2,5,6,7,1,2]
print(max(list2))
print(min(list2))
print(sum(list2))

print(' ')


greeting = "Hello, world!"
indexes = []
count = 0
for i in greeting:
    if i == 'o':
        count += 1
        indexes.append(i) # we put here exactly the index, not the letter
print(count)
print(indexes)


print('===')
myy_list = [1, 2, 3, 4, 5]
myy_list[0] = 33
print(myy_list)