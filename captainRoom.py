k = int(input().strip())
rooms = list(map(int, input().split()))

idealSum = sum(set(rooms)) * k
actualSum = sum(rooms)
captainRoom = (idealSum - actualSum) // (k-1)
print(captainRoom)
