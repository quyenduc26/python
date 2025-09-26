# Input: s = "()[]{}"
# Output: true

# Input: s = "([)]"
# Output: false

def isValid(s):
        """
        :type s: str
        :rtype: bool
        """
        openIndexes = []
        bracketsTable = {
            "(": ")",
            "[": "]",
            "{": "}"
        }

        if(len(s) % 2 != 0  ): return False
        for i in range(len(s)):
            if s[i] in bracketsTable:
                openIndexes.append(i)
                continue
            else: 
                if openIndexes: 
                    curOpenBracketIndex = openIndexes.pop() 
                else: return False
                if bracketsTable[s[curOpenBracketIndex] ] != s[i]: return False
        return True and len(s) != 1 and len(openIndexes) == 0
