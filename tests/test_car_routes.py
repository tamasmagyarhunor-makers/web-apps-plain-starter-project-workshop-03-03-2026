def test_get_cars(db_connection, web_client):
    db_connection.seed("seeds/cars.sql")

    response = web_client.get('/cars')

    assert response.status_code == 200

    assert response.data.decode('utf-8') == "\n".join([
        "Car(1, Mazda, MX5)",
        "Car(2, VW, ID Buzz)",
        "Car(3, Mercedes-Benz, A class)",
        "Car(4, Honda, Civic)",
        "Car(5, McLaren, F1 Senna GTR)"
    ])

def test_create_new_car(db_connection, web_client):
    db_connection.seed("seeds/cars.sql")

    response = web_client.post('/cars', data={
        'make': "Dacia",
        'model': "Sandero"
    })

    assert response.status_code == 200
    assert response.data.decode('utf-8') == "Car added successfully"

    response = web_client.get('/cars')

    assert response.status_code == 200
    assert response.data.decode('utf-8') == "\n".join([
        "Car(1, Mazda, MX5)",
        "Car(2, VW, ID Buzz)",
        "Car(3, Mercedes-Benz, A class)",
        "Car(4, Honda, Civic)",
        "Car(5, McLaren, F1 Senna GTR)",
        "Car(6, Dacia, Sandero)"
    ])
