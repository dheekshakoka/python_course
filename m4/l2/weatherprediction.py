weather = (1, 0, 0, 0, 1, 1, 1, 0)
sunny = weather.count(0)
rainy = weather.count(1)
if rainy > sunny:
    print("It will rain today.")
elif rainy == sunny:
    print("It will be rainy and sunny today.")
else:
    print("It will not rain today.")
