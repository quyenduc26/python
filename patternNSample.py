def isMatchedPattern(): #
    patternInp = input() 
    sampleInp = input() 
    pattern = {}
    splitedPattern = patternInp.split(" ")
    splitedSample = sampleInp.split(" ")
    if len(splitedPattern) != len(splitedSample): return False
    for i in range(len(splitedPattern)): 
        if splitedPattern[i] not in pattern:
            pattern[splitedPattern[i]] = splitedSample[i]
        else:
            if pattern[splitedPattern[i]] != splitedSample[i]:
                return False
            else:
                continue
    return True




print(isMatchedPattern())
        