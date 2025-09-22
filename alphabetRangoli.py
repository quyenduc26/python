   
# def print_rangoli(size):
#     # your code goes here
#     alphabet = "abcdefghijklmnopqrstuvwxyz"
#     maxNbOfAlphabet = size*2 -1 #5             
#     maxNbOfScore = maxNbOfAlphabet - 1 #4
#     charPerLine = maxNbOfAlphabet + maxNbOfScore
#     for i in range(size):
#         middlePattern = []
#         nbOfAlphabet = i*2 + 1
#         if nbOfAlphabet == 1: 
#             print(str(alphabet[size-1]).center(charPerLine, "-"))
#             continue
#         for j in range(nbOfAlphabet):
#             if j <= nbOfAlphabet // 2: 
#                 middlePattern.append(alphabet[size-j-1])
#             else: # 3,4
#                 middlePattern.append(alphabet[size - (nbOfAlphabet - j)])
#         print(str("-".join(middlePattern)).center(charPerLine,"-"))
#     for j in range(size-2, -1, -1):
#         middlePattern = []
#         nbOfAlphabet = j*2 + 1
#         if nbOfAlphabet == 1: 
#             print(str(alphabet[size-1]).center(charPerLine, "-"))
#             continue
#         for j in range(nbOfAlphabet):
#             if j <= nbOfAlphabet // 2: 
#                 middlePattern.append(alphabet[size-j-1])
#             else: # 3,4
#                 middlePattern.append(alphabet[size - (nbOfAlphabet - j)])
#         print(str("-".join(middlePattern)).center(charPerLine,"-"))
    
# print_rangoli(5)

import string
def print_rangoli(size):
    alpha = string.ascii_lowercase
    lines = []
    for i in range(1,size+1):
        if(i<size):
            left = alpha[size-1:size-i-1:-1]
        else:
            left = alpha[size-1::-1]
        print(left)
        right = left[::-1][1:]       
        row = "-".join(left + right)
        lines.append(row.center(4*size-3, "-"))

    for line in lines + lines[-2::-1]:
        print(line)
        
print_rangoli(3)