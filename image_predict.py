from PIL import Image
image = Image.open("five.png")
data = list(image.getdata())

for i in range(len(data)):
    data[i]= 255- data[i]
print(data)
# print("\n")
# image = Image.open("two.png")
# data = list(image.getdata())

# for i in range(len(data)):
#     data[i]= 255- data[i]
# print(data)

