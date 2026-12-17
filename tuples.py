# tuples are imutable -- you cannot change them after creation

coordinates = (4, 5);

print(coordinates); # (4, 5)
print (coordinates[1]); # 5

# list of tuples
coordinatesList = [(4, 5), (6, 7), (8, 9)];

print(coordinatesList[1]); # (6, 7)
print(coordinatesList[1][1]); # 7