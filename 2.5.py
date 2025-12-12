import re
ranges = open ("data2.txt")
ranges_list = []

for line in ranges:
    thisline = line.strip(",\n").split("-")
    thisline[0] = int(thisline[0])
    thisline[1] = int(thisline[1])
    ranges_list.append(thisline)
    #print(ranges_list)

#ranges_list = [[11,222],[345,597]] #test ranges
sum = 0
rxstring=r"(\d+)\1+"
for rng in ranges_list:
   n = rng[0]
   print(f"{rng[0]}-{rng[1]}")
   while n <= rng[1]:
        x = re.search(rxstring, str(n))
        if x:
            if x.group() == str(n):
                sum = sum + int(n)
                print(f"{n}")
        n+=1
print("total: "+str(sum))
