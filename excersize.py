numbers=[23,11,33,4]

i=numbers[0]
for _ in numbers[1:]:
    if _>i:
        print(_)

    i=_