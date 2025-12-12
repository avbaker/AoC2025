comb = open ("data1.txt")
instructions_list = []

for line in comb:
    thisline =line
    dir = thisline[0]
    length = thisline[1:]
    unit = [dir,int(length.strip())]
    #print(unit)
    instructions_list.append(unit)
pin = 50
password = 0
for instruction in instructions_list:
    if instruction[0] == 'L':
        pin -= instruction[1]
    else:
        pin += instruction[1]
    while pin < 0:
        pin += 100
    while pin > 99:
        pin -= 100
    if pin == 0:
        password+=1
    print(f"{instruction} \t {pin}")
print (f"password is {password}")