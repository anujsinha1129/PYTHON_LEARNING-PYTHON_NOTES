def filterhighsales(values,threshold):
    for amount in values:
        if amount>threshold:
            yield amount
value=[250,800, 450,1200,600]
threshold=500
for amoount in filterhighsales(value,threshold):
    print(amoount)