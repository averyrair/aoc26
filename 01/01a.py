ids = {}
with open("01.txt", "r") as f:
    for line in f:
        id = int(line.strip())
        if not id in ids:
            ids[id] = 1
        else:
            ids[id] += 1

    max_counts = [0, 0, 0]
    max_ids = [0, 0, 0]
    for item_id, count in ids.items():
        print(count, item_id)
        for i in range(3):
            if count > max_counts[i]:
                max_counts[i] = count
                max_ids[i] = item_id
                break

    print(max_counts, max_ids)
    print(max_ids[0] * max_ids[1] * max_ids[2])
