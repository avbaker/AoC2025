from loadData import *
rolls = loadData("data4.txt")
print(rolls[0])
input(rolls[-1])
totalrolls = 0
for row in range(len(rolls)):
    for col in range(len(rolls[row])-1):
        if rolls[row][col] == "@": #check if there is a roll
            surrounding_rolls = 0
            for x in range(-1,2): #check each surrounding block for rolls
                for y in range(-1,2):
                    print(f"trying ({x},{y})")
                    if x == 0 and y == 0:
                        print("skip centre")
                        pass #skip
                    elif row+x>=0 and row+x<=len(rolls)-1  and col+y>=0 and col+y<=len(rolls[row])-1:
                        if rolls[row+x][col+y] == "@": #found a roll
                            print(f"found at ({row+x},{col+y}) for {row},{col}")
                            surrounding_rolls += 1 #add to surrounding rolls
                        else:
                            print(f"not found at ({row+x},{col+y})")
                    else:
                        print("invalid")
            print(f"for {row},{col},there are {surrounding_rolls} surrounding rolls")
            if surrounding_rolls <4:#if there are less than 4 rolls surrounding row,col
                totalrolls+=1
print(f"there are {totalrolls} accessable rolls")



