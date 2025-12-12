def loadData(location):
    output = []
    f = open(location, 'r')
    for line in f:
        output.append(line.strip("\n"))
    return output


