CREATE TABLE IF NOT EXISTS S153 (
    SNO INTEGER PRIMARY KEY,
    NAME TEXT,
    NEIGHBOURHOOD TEXT,
    CUISINE TEXT,
    REVIEW REAL,
    PRICE TEXT,
    HEALTH TEXT
);

-- Insert sample data into the nomnom table
INSERT INTO S153 (SNO,NAME, NEIGHBOURHOOD, CUISINE, REVIEW, PRICE, HEALTH) VALUES
    (1, 'Peter', 'Brooklyn', 'Steak', 4.4, '$$$$','A'),
    (2, 'Jongro', 'Midtown', 'Korean', 3.5, '$$', 'A'),
    (3, 'Pocha', 'Midtown', 'Pizza', 4,'$$$', 'B'),
    (4, 'Lighthouse', 'Queens','Chinese', 3.9, '$','A'),
    (5, 'Minca', 'Chinatown', 'Chinese', 4.6, '$$$', ' C');
    
SELECT * FROM S153;


