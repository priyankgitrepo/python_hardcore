def dedup_set (numbers:list) -> list:
    dedup = []
    seen = set()
    for num in numbers:
        if num in seen:
            if num not in dedup:
                dedup.append(num)
            print(num)
        else:
            seen.add(num)
    return seen

print(dedup_set([10, 20, 10, 30, 20, 10, 40, 50,50]))    