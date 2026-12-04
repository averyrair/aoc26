ids = {}
with open("01.txt", "r") as f:
    for line in f:
        id = int(line.strip())
        if not id in ids:
            ids[id] = 1
        else:
            ids[id] += 1

    min_counts = [10000, 100000, 100000]
    min_ids = [0, 0, 0]
    for item_id, count in ids.items():
        print(count, item_id)
        for i in range(3):
            if min_counts[i] != max(min_counts):
                continue
            if count < min_counts[i]:
                min_counts[i] = count
                min_ids[i] = item_id
                break

    print(min_counts, min_ids)
    print(min_ids[0] * min_ids[1] * min_ids[2])
