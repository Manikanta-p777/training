class Vehicle:
    def __init__(self,brand,model,year,price):
        self.brand=brand
        self.model=model
        self.year=year
        self.price=price
        import datetime
        if year > datetime.datetime.now().year:
            raise ValueError("Year cannot be in the future")
        if price<=0:
            raise ValueError("Enter valid price")

    def display_vehicle_details(self):
        print("Brand: {}".format(self.brand))
        print("Model: {}".format(self.model))
        print("Year: {}".format(self.year))
        print("price: {}".format(self.price))
    def get_price(self):
        return self.price
class Car(Vehicle):
    def __init__(self,brand,model,year,price,number_of_doors,fuel_type,milage):
        super().__init__(brand,model,year,price)
        self.number_of_doors=number_of_doors
        self.fuel_type=fuel_type
        self.milage=milage
        if milage<=0:
            raise ValueError("enter valid milage")
        if fuel_type not in ["Diesel","Petrol","Electric"]:
            raise ValueError("enter valid fuel_type type,fuel_type must be Diesel or Petrol or Electric")
        
    def display_vehicle_details(self):
        super().display_vehicle_details()
        print("number_of_doors: {}".format(self.number_of_doors))
        print("fuel_type: {}".format(self.fuel_type))
        print("milage: {}".format(self.milage))
        
    def honk(self):
        print("Car Honk: Beep Beep!")
class Bike(Vehicle):
    def __init__(self,brand,model,year,price,engine_capacity,fuel_type,top_speed):
        super().__init__(brand,model,year,price)
        self.engine_capacity=engine_capacity
        self.fuel_type=fuel_type
        self.top_speed=top_speed
        if engine_capacity<=0:
            raise ValueError("Enter valid engine_capacity")
        if fuel_type not in ["Diesel","Petrol","Electric"]:
            raise ValueError("enter valid fuel_type type,fuel_type must be Diesel or Petrol or Electric")
        if top_speed<=0:
            raise ValueError("enter valid top_speed")
        
    def display_vehicle_details(self):
        super().display_vehicle_details()
        print("engine_capacity: {}cc".format(self.engine_capacity))
        print("fuel_type: {}".format(self.fuel_type))
        print("top_speed: {}".format(self.top_speed))
    def kick_start(self):
        print("Bike Kick Start Activated!")
class EvCar(Car):
    def __init__(self,brand,model,year,price,number_of_doors,fuel_type,milage,battery_capacity):
        super().__init__(brand,model,year,price,number_of_doors,fuel_type,milage)
        self.battery_capacity=battery_capacity
        
        if battery_capacity<=0:
            raise ValueError("enter valid battery_capacity")
        
    def display_vehicle_details(self):
        super().display_vehicle_details()
        print("battery_capacity: {}kmh".format(self.battery_capacity))
class OrderVehicle:
    def __init__(self,delivery_type,delivery_address):
        self.delivery_type=delivery_type
        self.delivery_address=delivery_address
        self.items=[]
    
    def add_item(self,product,quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")
        item=(product,quantity)
        self.items.append(item)
    def display_order_details(self):
        for product,quantity in self.items:
            product.display_vehicle_details()
            print("quantity: {}".format(quantity))
            print()
        print("---------------------")
        total_bill=self.get_total_bill()
        print("total_bill: {}".format(total_bill))
        
    def get_total_bill(self):
        total=0 
        for product,quantity in self.items:
            total+=product.get_price()*quantity
        return total
    def place_order(self):
        print("Thankyou for shopping")
        
c=Car("Toyota", "Innova", 2022, 1800000, 4, "Diesel", 12)  
b=Bike("Royal Enfield", "Classic 350", 2023, 220000, 350, "Petrol", 120)  
ev=EvCar("Tesla", "Model 3", 2022, 3500000, 4, "Electric", 25, 75) 

o = OrderVehicle("Noraml","Parvathipuram")
o.add_item(c,2)
o.add_item(b,1) 
o.add_item(ev,3)
o.display_order_details()
o.place_order()