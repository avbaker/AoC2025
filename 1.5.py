comb = open ("data1.txt")
instructions_list = []
def tick (direction):
    global pin
    global password
    if direction == 'L':
        pin -= 1

    elif direction == 'R':
        pin += 1
    if pin == -1:
        pin = 99
    elif pin ==100:
        pin = 0
    if pin == 0:
        password += 1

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
    for num in range(instruction[1]):
        tick(instruction[0])
    print(f"{instruction} \t {pin}")
print (f"password is {password}")