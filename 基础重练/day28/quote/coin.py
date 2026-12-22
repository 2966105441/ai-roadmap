class Coin:
    def __init__(self,name,code,price,cny):
        self.name = name
        self.code = code
        self.price = price
        self.cny = cny

    def show(self):
        print(f"{self.name}  {self.cny}CNY")

if __name__ == "__main__":
    c = Coin("腾讯控股","0700.HK",380.4,350.46)
    print(c.name,c.cny)
    c.show()