#   First, I need to open the file up. 
#   Then, I will search the number, going by increments of 13 (1-13, 2-14, 3-15, etc.)
#   As I look at sets of numbers, I will multiply the sets together
#   Once one set is multiplied, I will check if it is bigger than a biggestMult variable. 
#   If it is larger, set biggestMult to the current number.

with open("bignum.txt", 'r') as numfile:
    bignum = numfile.read()
    largestMult = 0
    mult = 0
    for i in range(len(bignum)):
        tempNum = bignum[i:i+13] #here
        numList = []

        for j in range(len(str(tempNum))):
            numList = int(tempNum[j])

            for k in range(len(numList)):
                
                mult *= numList[k]
        if mult > largestMult:
            largestMult = mult
    print(largestMult)
