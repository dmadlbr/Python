# Constructor method 

# Syntax
# class ClassName:    
# def __init__(self):             
    # Initialization code     
    
class Fruits:
    def __init__(self):
        print('Constructor called')  # The __init__() method is automatically called when f1 is created.

# creating an object
f1 = Fruits()


# Parameterized Constructor
class Vegetables:
    def __init__(self, color, name):
        self.color = color
        self.name = name
        print(f'my vegetable is {self.name} and is {color} in color')
veg = Vegetables('orange', 'carrot')
print(veg.color)

class Cake():
    def __init__(self,flavour,event):
        self.flavour=flavour
        self.event=event
    def dessert(self,name):
        print(f'my cake is {name} having {self.flavour} flavour for {self.event}')
            
cake1 = Cake('chocolate','anniversary')
cake1.dessert('Truffle')

# Default Values in Constructor
class Icecream():
    def __init__(self,event,flavour = 'strawberry'):
        self.flavour=flavour
        self.event=event  
    def dessert2(self,name):
           print(f'my cake is {name} having {self.flavour} flavour for {self.event}')
                       
icecream1 = Icecream('anniversary') 
icecream1.dessert2()