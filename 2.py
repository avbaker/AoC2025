ranges = open ("data2.txt")
ranges_list = []

for line in ranges:
    thisline = line.strip(",\n").split("-")
    thisline[0] = int(thisline[0])
    thisline[1] = int(thisline[1])
    ranges_list.append(thisline)
    #print(ranges_list)
sum = 0
for rng in ranges_list:
   n = rng[0]

   while n <= rng[1]:
       #print(n)
       if len(str(n))%2 == 0:

           if str(n)[:len(str(n))//2] == str(n)[len(str(n))//2:] :
               sum+=n
       n+=1

print(sum)
