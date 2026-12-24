from PIL import Image
import os


class Data:
    '''
    Класс для загрузки фотографий.

    dir - Путь в папку с файлами
    train_dir - 
    test_dir - 
    self.categories по умолчанию равен 10 для цифр (дополнительно нужно дополнить возможность изменения)
    '''
    def __init__(self, dir, train_dir="train", test_dir="test"):
        self.dir = dir
        self.train_dir = train_dir
        self.test_dir = test_dir
        self.train = (os.listdir(f"{dir}/{train_dir}"))
        self.test = (os.listdir(f"{dir}/{test_dir}"))
        self.categories = 10


    def load_file_to_matrix(self, image, activ=1, passiv=0):
        img = Image.open(image)
        x, y = img.size
        return [[activ if img.getpixel((col, row)) else passiv for col in range(y)] for row in range(x)]


    def equability_files(self):
        pass


    def create_data(self, test=False, equability=False, amount=0):
        if equability:
            if amount == 0: amount = 1000
        data_x = [self.load_file_to_matrix(f"{self.dir}/{self.train_dir}/{file}") for file in self.train]
        data_y = [file[0] for file in self.train]
        return data_x, data_y




f = Data("mnist")
print(f.dir)
# print(f.train)
for row in f.load_file_to_matrix('mnist/train/3_000037.png'):
    print(*row)
print(f.create_data())