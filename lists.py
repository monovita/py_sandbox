friends = ["Kevin", "Karen", "Jim", "Oskar", "Toby"]

print(friends[1:]); # ['Karen', 'Jim', 'Oskar', 'Toby']

print(friends[1:3]); # ['Karen', 'Jim']

friends[1] = "Mike";
print(friends); # ['Kevin', 'Mike', 'Jim', 'Oskar', 'Toby']

luckyNumbers = [8, 4, 15, 16, 42, 23];

friends.extend(luckyNumbers);
print(friends); # ['Kevin', 'Mike', 'Jim', 'Oskar', 'Toby', 8, 4, 15, 16, 42, 23]

friends.append("Creed"); 
print(friends); # ['Kevin', 'Mike', 'Jim', 'Oskar', 'Toby', 8, 4, 15, 16, 42, 23, 'Creed']

friends.insert(1, "Kelly");
print(friends); # ['Kevin', 'Kelly', 'Mike', 'Jim', 'Oskar', 'Toby', 8, 4, 15, 16, 42, 23, 'Creed']

friends.pop();
print(friends); # ['Kevin', 'Kelly', 'Mike', 'Jim', 'Oskar', 'Toby', 8, 4, 15, 16, 42, 23]

print(friends.index("Kevin")); # 0

friends.insert(1, "Kelly");
print(friends.count("Kelly")); # 2

luckyNumbers.sort();
print(luckyNumbers); # [4, 8, 15, 16, 23, 42]

luckyNumbers.reverse();
print(luckyNumbers); # [42, 23, 16, 15, 8, 4]

friends2 = friends.copy();
print(friends2); # ['Kevin', 'Kelly', 'Kelly', 'Mike', 'Jim', 'Oskar', 'Toby', 8, 4, 15, 16, 42, 23]