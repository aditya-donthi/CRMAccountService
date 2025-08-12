class Item:
    
    @property
    def price(self):
        return self.__price
    
    def __init__(self, p:int):
        self.__price = p

i = Item(100)
i.__price = 200
print(i.price)

'''
i.price = 200

j = Item()
j.price = 300


Item.price = 500
print(Item.price)
print(i.price)
print(j.price)


i.name = "test"
print(i.name)
'''