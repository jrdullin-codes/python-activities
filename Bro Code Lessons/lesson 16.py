#Collection = single "variable" used to store multiple values
# List = [] ordered ang changeable. Duplicates okay.
# Set = {} unordered and immutable, but Add,/Remove OK. NO duplicates
# tuple = () ordered and unchangeable. Duplicates OK. FASTER

#LIST
fruit = ["apple", "banana", "cherry", "orange"]
# print(dir(fruit))
# print(help(fruit))
# print(len(fruit))
# print("coconut" in fruit) #pang check kung naa ba sa list
# fruit[0] = "banana" #maka change kung unsay naa sa list
# fruit.append("mango") #para maka add ug word sa last
# fruit.remove("orange") #para maka remove ug word sa list
# fruit.insert(0, "mango") #para maka add ug word sa nga ikaw mag bout kung asa
# fruit.sort() #maka arrange alphabetically
# fruit.reverse() #para ma reverse and imong naa sa list
# fruit.clear() #para ma clear ang tanan naa sa list
# print(fruit.index("cherry")) #para ma check niya kung unsa ang len sa imong word sa list
# print(fruit.count("apple")) #para ma ihap niya kung pila kabouk ang imong word sa imong list


# print(fruit)
# print(fruit[0])
# print(fruit[1])
# print(fruit[2])

# print(fruit[0:3])
# print(fruit[::2])
# print(fruit[::-1])

# for i in fruit:
#     print(i)

# for i in fruit:
#     print(fruit)

# for i in fruit:
#     print(i, end=", ")

#SET
# fruit = {"apple", "banana", "cherry", "orange"}
# print(dir(fruit))
# print(help(fruit))
# print(len(fruit))
# print("coconut" in fruit) #pang check kung naa ba sa list

# fruit.add("mango") #para maka add ug word sa list
# fruit.remove("orange") #para maka remove ug word sa list
# fruit.pop() #random remove word sa list
# fruit.clear() #para ma clear ang tanan naa sa list

# print(fruit)

#TUPLE
# fruit = ("apple", "banana", "cherry", "orange")
# print(dir(fruit))
# print(help(fruit))
# print(len(fruit))
# print("coconut" in fruit) #pang check kung naa ba sa list
# print(fruit.index("apple")) #para ma check niya kung unsa ang len sa imong word sa list
# print(fruit.count("apple")) #para ma ihap niya kung pila kabouk ang imong word sa imong list

# print(fruit)

# for i in fruit:
#     print(i)