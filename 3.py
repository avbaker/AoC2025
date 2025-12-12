batterysfile = open ("data3.txt")
batteries = []

for line in batterysfile:
    thisbattery = []
    thisline = line.strip(",\n")
    for char in thisline:
        thisbattery.append(int(char))
    batteries.append(thisbattery)
    #print(ranges_list)
sum = 0
def findmax(thisbattery):
    return max(thisbattery)

def sumjoltage(thisbattery):
    num1 = findmax(thisbattery[:-1])
    num2 = findmax(thisbattery[thisbattery.index(num1)+1:])
    print(str(num1) + "," + str(num2))
    return int(str(num1) + str(num2))
for battery in batteries:
    print(battery)
    sum += sumjoltage(battery)
print(sum)