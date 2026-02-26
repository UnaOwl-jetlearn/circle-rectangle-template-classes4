class Family():
    def __init__(self, age,name,height,hair_color,):
        self.age=age
        self.name=name
        self.height=height
        self.hair_color=hair_color
    
    def eating(self):
        print("eating breakfest, lunch...")
    
object1 = Family(13,"Una",5.4,"brown",)
object2 = Family(20,"Ana",5.11,"dark_brown")

print(object1.age)
print(object2.name)
object1.eating()