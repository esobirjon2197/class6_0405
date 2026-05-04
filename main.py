
# 11-m
class Kompyuter:
    def __init__(self, nomi, xotira):
        self.nomi = nomi
        self.__xotira = xotira

    def yuklash(self, gb):
        self.__xotira -= gb

    def ochirish(self, gb):
        self.__xotira += gb

    def info(self):
        print(f"Kompyuter: {self.nomi}")
        print(f"Xotira: {self.__xotira} GB")


c1 = Kompyuter("HP", 256)
c1.info()

c1.yuklash(50)
c1.info()

c1.ochirish(20)
c1.info()


# 12-m
class Kino:
    def __init__(self, nomi, reyting=0):
        self.nomi = nomi
        self.__reyting = reyting

    def baho_qosh(self, baho):
        self.__reyting += baho

    def info(self):
        print(f"Kino: {self.nomi}")
        print(f"Reyting: {self.__reyting}")


k1 = Kino("Avatar", 8)
k1.info()

k1.baho_qosh(2)
k1.info()
