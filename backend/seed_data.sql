-- Clear existing data
DELETE FROM rentals;
DELETE FROM cars;

-- =========================
-- INSERT CARS (3 models per make)
-- =========================

INSERT INTO cars (id, make, model, year, daily_rate, available) VALUES
-- Toyota
(1, 'Toyota', 'Camry', 2022, 100, 1),
(2, 'Toyota', 'Corolla', 2021, 95, 1),
(3, 'Toyota', 'Fortuner', 2023, 150, 1),

-- Honda
(4, 'Honda', 'Civic', 2021, 90, 1),
(5, 'Honda', 'City', 2022, 85, 1),
(6, 'Honda', 'Amaze', 2020, 70, 1),

-- Hyundai
(7, 'Hyundai', 'i20', 2023, 80, 1),
(8, 'Hyundai', 'Creta', 2022, 110, 1),
(9, 'Hyundai', 'Venue', 2021, 95, 1),

-- Kia
(10, 'Kia', 'Seltos', 2022, 110, 1),
(11, 'Kia', 'Sonet', 2021, 100, 1),
(12, 'Kia', 'Carens', 2023, 120, 1),

-- Maruti
(13, 'Maruti', 'Swift', 2020, 70, 1),
(14, 'Maruti', 'Baleno', 2022, 85, 1),
(15, 'Maruti', 'Brezza', 2023, 105, 1);

INSERT INTO rentals (id, car_id, user_name, start_date, end_date) VALUES
(1, 1, 'Alice', '2026-04-25 10:00:00', '2026-04-28 10:00:00'),
(2, 4, 'Bob', '2026-05-01 09:00:00', '2026-05-03 09:00:00'),
(3, 7, 'Charlie', '2026-05-02 10:00:00', '2026-05-05 10:00:00'),
(4, 10, 'David', '2026-05-03 11:00:00', '2026-05-06 11:00:00'),
(5, 13, 'Eva', '2026-05-04 12:00:00', '2026-05-07 12:00:00');