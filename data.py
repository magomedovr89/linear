from PIL import Image
import os


class Data:
    def __init__(self, dir, train_dir="train", test_dir="test"):
        self.dir = dir
        self.train = (os.listdir(f"{dir}/{train_dir}"))
        self.test = (os.listdir(f"{dir}/{test_dir}"))


    def load_file_to_matrix(self, image, activ=1, passiv=0):
        img = Image.open(image)
        x, y = img.size
        return [[activ if img.getpixel((col, row)) else passiv for col in range(y)] for row in range(x)]


    def create_data(self):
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




f = Data("mnist")
print(f.dir)
# print(f.train)
for row in f.load_file_to_matrix('mnist/train/3_000037.png'):
    print(*row)
