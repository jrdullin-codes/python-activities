# import Answer as a1
# from Activity2 import Answer as a2
# from Activity3 import Answer as a3
# from Activity4 import Answer as a4
# from Activity5 import Answer as a5
#
# print(f"1. {a1.myList}")

# with open("lyrics") as f:
#     print(f.read())
#
# with open("CodingActivityAnswer.txt", "w") as f:
#     f.write("Hello\n")
#     f.write("Among experiment")
#
# with open("CodingActivityAnswer.txt") as f:
#     print(f.read())

# with open("testing.txt") as f:
#     code = f.read()
#
# exec

addedbyEleven = []
addedbyTwelve = []
addedbyThirteen = []
addedbyFourteen = []
addedbyFifteen = []

from Folder123.Activity123.Activity2 import myList as ML
from Folder123.Activity123.Activity2 import myDict as MD

for i in ML.myList:

    for j in MD.myDict["My favorite num"]:
        if j == 11:
            result = i + j
            addedbyEleven.append(result)
        elif j == 12:
            result = i + j
            addedbyTwelve.append(result)
        elif j == 13:
            result = i + j
            addedbyThirteen.append(result)
        elif j == 14:
            result = i + j
            addedbyFourteen.append(result)
        elif j == 15:
            result = i + j
            addedbyFifteen.append(result)

print(addedbyEleven)
print(addedbyTwelve)
print(addedbyThirteen)
print(addedbyFourteen)
print(addedbyFifteen)

# from School_Purposes.Study import module