class Driver:
    def __init__(self, driver_id, name, license_no):
        self.driver_id = driver_id.strip().upper()
        self.name = name.strip().title()
        self.license_no = license_no.strip().upper()

    def to_dict(self):
        return {
            "driver_id": self.driver_id,
            "name": self.name,
            "license_no": self.license_no
        }


class Vehicle:
    def __init__(self, reg_no, driver_name, mileage=0.0):
        self.reg_no = reg_no.strip().upper()
        self.driver_name = driver_name.strip().title()
        self.mileage = float(mileage)
        self.vehicle_type = "Generic"

    def calculate_trip_cost(self, distance_km, fuel_price):
        raise NotImplementedError("Subclasses must implement calculate_trip_cost")

    def calculate_maintenance_cost(self, service_type):
        raise NotImplementedError("Subclasses must implement calculate_maintenance_cost")

    def to_dict(self):
        return {
            "reg_no": self.reg_no,
            "vehicle_type": self.vehicle_type,
            "driver_name": self.driver_name,
            "mileage": self.mileage
        }


class Car(Vehicle):
    def __init__(self, reg_no, driver_name, mileage=0.0):
        super().__init__(reg_no, driver_name, mileage)
        self.vehicle_type = "Car"
        self.km_per_liter = 15.0

    def calculate_trip_cost(self, distance_km, fuel_price):
        return round((distance_km / self.km_per_liter) * fuel_price, 2)

    def calculate_maintenance_cost(self, service_type):
        rates = {"Oil Change": 1500, "Tire Replacement": 4000, "General Service": 2500}
        return rates.get(service_type, 2000)


class Bus(Vehicle):
    def __init__(self, reg_no, driver_name, mileage=0.0):
        super().__init__(reg_no, driver_name, mileage)
        self.vehicle_type = "Bus"
        self.km_per_liter = 5.0

    def calculate_trip_cost(self, distance_km, fuel_price):
        return round((distance_km / self.km_per_liter) * fuel_price, 2)

    def calculate_maintenance_cost(self, service_type):
        rates = {"Oil Change": 4500, "Tire Replacement": 18000, "General Service": 8000}
        return rates.get(service_type, 6000)


class Truck(Vehicle):
    def __init__(self, reg_no, driver_name, mileage=0.0, load_tons=5.0):
        super().__init__(reg_no, driver_name, mileage)
        self.vehicle_type = "Truck"
        self.km_per_liter = 3.5
        self.load_tons = float(load_tons)

    def calculate_trip_cost(self, distance_km, fuel_price):
        fuel = (distance_km / self.km_per_liter) * fuel_price
        load_fee = distance_km * (self.load_tons * 0.8)
        return round(fuel + load_fee, 2)

    def calculate_maintenance_cost(self, service_type):
        rates = {"Oil Change": 6000, "Tire Replacement": 25000, "General Service": 11000}
        return rates.get(service_type, 8500)