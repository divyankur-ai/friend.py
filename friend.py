friends = {
    "id1": {"name": "gaurav", "class": "IX"},
    "id2": {"name": "prem", "class": "IX"},
    "id3": {"name": "prem", "class": "IX"},
    "id4": {"name": "anuj", "class": "IX"},
}

result = []

for friend in friends.values():
    if friend not in result:
        result.append(friend)
for friend in result:
    print(friend)