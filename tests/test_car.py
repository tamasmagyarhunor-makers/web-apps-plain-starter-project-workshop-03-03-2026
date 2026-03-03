from lib.car import Car

def test_car_instantiates():
    car = Car(1, 'BMW', 'M5')

    assert car.id == 1
    assert car.make == 'BMW'
    assert car.model == 'M5'

def test_two_cars_equal_if_same_attributes():
    car = Car(1, 'BMW', 'M5')
    car2 = Car(1, 'BMW', 'M5')

    assert car == car2

def test_car_formats_nicely():
    car = Car(1, 'BMW', 'M5')

    assert str(car) == 'Car(1, BMW, M5)'