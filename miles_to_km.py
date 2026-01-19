import sys 
if len(sys.argv) == 2:
    miles = int (sys.argv[1])
else:
    miles = 1

km = miles * 1.609
print(f"{miles} Miles in km is: {km}")