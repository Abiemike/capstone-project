CREATE TABLE IF NOT EXISTS customers (
  CustomerID INTEGER PRIMARY KEY,
  Name TEXT, Age INTEGER, PurchaseAmount REAL, Country TEXT, Date TEXT
);

CREATE TABLE IF NOT EXISTS customers_final (
  customerid INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  age INTEGER CHECK (age BETWEEN 18 AND 100),
  purchaseamount REAL CHECK (purchaseamount > 0),
  country TEXT NOT NULL,
  date TEXT NOT NULL,
  age_group TEXT,
  purchase_category TEXT,
  year INTEGER, month INTEGER, quarter INTEGER
);
