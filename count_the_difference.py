putin = input("Please enter the chosen dictionary: ")
with open(putin) as file:
    for lines in file:
        totalsame = 0
        words = lines.split()
        if len(words) != 2:
            pass
        else:
            g=0
            letters = []
            if len(words[0]) != len(words[1]):
                pass
            else:
                for i in words[0]:
                    letters.append(i)
                for x in words[1]:
                    if x != letters[g]:
                        totalsame+=1
                    g+=1
                print(totalsame)