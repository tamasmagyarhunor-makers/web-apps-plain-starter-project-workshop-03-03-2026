from lib.car import Car

class CarRepository:
    def __init__(self, connection):
        self.connection = connection

    def all(self):
        car_rows = self.connection.execute('SELECT * FROM cars')

        cars = []

        for row in car_rows:
            car = Car(row['id'], row['make'], row['model'])
            cars.append(car)
        
        return cars