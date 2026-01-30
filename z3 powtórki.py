def WskażPowtórki(liczby):
    if len(liczby) < 4:
        return (-1, -1)

    prevSums = {}
    queue = [liczby[0], liczby[1], liczby[2]]
    currSum = sum(queue)

    prevSums[currSum] = 0
    for i in range(3, len(liczby)):
        a = liczby[i]
        currSum -= queue.pop(0)
        queue.append(a)
        currSum += a
        if currSum in prevSums:
            return (prevSums[currSum], i - 2)
        prevSums[currSum] = i - 2

    return (-1, -1)
    #return (indeks1, indeks2)
    #w wypadku braku powtórki zwrócić (-1,-1)
