DROP TABLE IF EXISTS cars;
DROP SEQUENCE IF EXISTS cars_id_seq;

-- Then, we recreate them
CREATE SEQUENCE IF NOT EXISTS cars_id_seq;
CREATE TABLE cars (
    id SERIAL PRIMARY KEY,
    make VARCHAR(255),
    model VARCHAR(255)
);

-- Finally, we add any records that are needed for the tests to run
INSERT INTO cars (make, model) VALUES 
    ('Mazda', 'MX5'),
    ('VW', 'ID Buzz'),
    ('Mercedes-Benz', 'A class'),
    ('Honda', 'Civic'),
    ('McLaren', 'F1 Senna GTR');
