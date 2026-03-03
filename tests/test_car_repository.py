from lib.car import Car

from lib.car_repository import CarRepository

def test_get_all_records(db_connection):
    db_connection.seed("seeds/cars.sql")

    repository = CarRepository(db_connection)

    cars = repository.all()

    assert cars == [
        Car(1, 'Mazda', 'MX5'),
        Car(2, 'VW', 'ID Buzz'),
        Car(3, 'Mercedes-Benz', 'A class'),
        Car(4, 'Honda', 'Civic'),
        Car(5, 'McLaren', 'F1 Senna GTR')
    ]