# number = 5
# multiplier = 8
# answer = 0
#
# # add your loop after this comment
# for i in range(0, multiplier):
#     answer += number
# print(answer)

# _____________________________________

data = [
    "Andromeda - Shrub",
    "Bellflower - Flower",
    "China Pink - Flower",
    "Daffodil - Flower",
    "Evening Primrose - Flower",
    "French Marigold - Flower",
    "Hydrangea - Shrub",
    "Iris - Flower",
    "Japanese Camellia - Shrub",
    "Lavender - Shrub",
    "Lilac - Shrub",
    "Magnolia - Shrub",
    "Peony - Shrub",
    "Queen Anne's Lace - Flower",
    "Red Hot Poker - Flower",
    "Snapdragon - Flower",
    "Sunflower - Flower",
    "Tiger Lily - Flower",
    "Witch Hazel - Shrub",
]

flowers = []
shrubs = []

# write your code here
for item in data:
    if "Flower" in item:
        flowers.append(item)
    else:
        shrubs.append(item)
print(flowers)
print()
print(shrubs)
