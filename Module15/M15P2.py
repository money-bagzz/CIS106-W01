class Car:
    def __init__(self, make, model, sticker_price):
        self.make = make
        self.model = model
        self.sticker_price = sticker_price
    
    def get_make(self):
        return self.make
    
    def get_model(self):
        return self.model
    
    def get_sticker_price(self):
        return self.sticker_price
    
    def discount_price(self):
        return self.sticker_price * 0.90
    
class Sportcar(Car):
    def __init__(self, make, model, sticker_price):
        super().__init__(make, model, sticker_price)
        
        self.sport_wheels = "N"
        self.sport_engine = "N"
        self.sport_interior = "N"
        
    def SportWheels(self, option):
        self.sport_wheels = option.upper()
        
    def SportEngine(self, option):
        self.sport_engine = option.upper()
        
    def SportInterior(self, option):
        self.sport_interior = option.upper()
        
    def updated_price(self):
        price = self.discount_price()
        
        if self.sport_wheels == "Y":
            price += 1000.00
        
        if self.sport_interior == "Y":
            price += 2000.00
            
        if self.sport_engine == "Y":
            price += 3000.00
            
        return price
    
car1 = Car("Hyundai", "Elantra", 23950.00)
car2 = Car("Nissan", "Rogue SV", 32500.00)

sportcar1 = Sportcar("Volkswagen", "Atlas", 39310.00)
sportcar2 = Sportcar("Ford", "Ranger XL", 35445.00)

sportcar1.SportWheels("N")
sportcar1.SportEngine("N")
sportcar1.SportInterior("N")

sportcar2.SportWheels("Y")
sportcar2.SportEngine("Y")
sportcar2.SportInterior("Y")

print("\nRegular Car Information")

for car in [car1, car2]:
    print("\nMake:", car.get_make())
    print("Model:", car.get_model())
    print("Sticker Price: $", format(car.get_sticker_price(), ".2f"))
    print("Discount Price: $", format(car.discount_price(), ".2f"))

print("\nSport Car Information:")

for sportcar in [sportcar1, sportcar2]:
    print("\nMake:", sportcar.get_make())
    print("Model:", sportcar.get_model())
    print("Sticker Price: $", format(sportcar.get_sticker_price(), ".2f"))
    print("Discount Price: $", format(sportcar.discount_price(), ".2f"))
    
    print("Sport Wheels:", sportcar.sport_wheels)
    print("Sport Engine:", sportcar.sport_engine)
    print("Sport Interior", sportcar.sport_interior)
    
    print("Updated Price: $", format(sportcar.updated_price(), ".2f"))