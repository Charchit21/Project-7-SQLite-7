import sqlite3
database = 'DATABASESQLitePy.db'
conn = sqlite3.connect(database)
import numpy as np
import pandas as pd
print("Connected successfully")
tables = pd.read_sql("""SELECT *
                     FROM S153;""",conn)
print(tables)


result = pd.read_sql("""SELECT S153.SNO, S153.NAME, S153.REVIEW, Suplier1.STATUS
    FROM S153
    INNER JOIN Suplier1
    ON S153.SNO = Suplier1.SNO;""", conn)
print(result)

result2 = pd.read_sql("""SELECT SNO, NAME, STATUS
    FROM S153
    LEFT JOIN Suplier1
    ON S153.SNO = Suplier1.SNO;""", conn)

print(result2)

joined_cross = pd.read_sql("""SELECT S153.SNO, S153.NAME, Suplier1.STATUS
FROM S153
CROSS JOIN Suplier1""", conn)
print(joined_cross)

union = pd.read_sql("""SELECT NAME
FROM S153
UNION
SELECT CITY
FROM Suplier1""", conn)