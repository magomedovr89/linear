from PIL import Image
from random import randint
from pprint import pprint
import os

def f(image):

    img = Image.open(image)
    x, y = img.size


    res = []
    for row in range(x):
        t = [1 if img.getpixel((col, row)) else -1 for col in range(y)]
        res.append(
            [
                t,
                sum(t)]
            )
    return res

def beatiful_print(lst):
    for row in lst:
        print(*row[0], " | ", row[1])


files = (os.listdir("mnist/train"))

# beatiful_print(f(f'mnist/train/{files[randint(0, 10000)]}'))

def create_data(files, test=0):
    data_x = []
    data_y = []
    count = 0
    for file in files:
        if test == 0:
            dir = "mnist/train/"
        else:
            dir = "mnist/test/"
        t = []
        for i in f(dir + file):
            t.extend(i[0])
        data_x.append(t)
        data_y.append(int(file[0]))
        count += 1
        if count == -1:
            break
    return data_x, data_y



