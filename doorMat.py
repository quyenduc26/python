# # Enter your code here. Read input from STDIN. Print output to STDOUT
n, m = map(int, input().split())
pattern1 = ".|."
pattern2 = "WELCOME"
l = n//2
for i in range(n):
    if i != l : 
        if i < l:
            nbScore = m - 3*(i*2 + 1) 
            for j in range(nbScore + 1):
                if j != nbScore/2 : 
                    print("-", end="")
                else:
                    print(pattern1*(i*2 + 1), end="")
            print()
        else: 
            nbScore = m -3*((l*2)+1 - (i-l)*2)  
            for j in range(nbScore + 1): 
                if j != nbScore/2 :
                    print("-", end="")
                else:
                    print(pattern1*((l*2)+1 - (i-l)*2), end="")
            print()
    else:
        nbScore = m - len(pattern2) 
        for i in range(nbScore+ 1):
            if i != nbScore/2:
                print("-", end="")
            else:
                print(pattern2, end="")
        print()

#center()
N,M = 11,33
for i in range(1, N, 2): 
    print( ('.|.' * i).center(M, '-') )
print(str('WELCOME').center(M, '-'))
for i in range(N-2, -1, -2): 
    print( ('.|.' * i).center(M, '-') )