create database sql_practise_questions;
use sql_practise_questions;
CREATE TABLE Products (
    ProductID INT PRIMARY KEY,
    ProductName VARCHAR(100),
    Category VARCHAR(50),
    Price DECIMAL(10,2),
    Stock INT,
    Rating DECIMAL(2,1),
    Discount DECIMAL(5,2) NULL
);
INSERT INTO Products
(ProductID, ProductName, Category, Price, Stock, Rating, Discount)
VALUES
(101, 'Samsung Phone', 'Electronics', 25000, 15, 4.5, 10),
(102, 'Nike Shoes', 'Fashion', 3500, 25, 4.2, 15),
(103, 'Apple iPhone', 'Electronics', 75000, 8, 4.8, NULL),
(104, 'Puma T-Shirt', 'Fashion', 1200, 40, 3.9, 20),
(105, 'Dell Laptop', 'Electronics', 55000, 5, 4.6, 5),
(106, 'Wooden Chair', 'Furniture', 4500, 12, 4.1, NULL),
(107, 'Samsung TV', 'Electronics', 42000, 0, 4.3, 12),
(108, 'Office Table', 'Furniture', 8500, 10, 4.0, 8),
(109, 'Adidas Shoes', 'Fashion', 5000, 18, 4.7, 10),
(110, 'HP Laptop', 'Electronics', 48000, 7, 4.4, NULL);
SELECT ProductName, Price, Rating
FROM Products
WHERE Category IN ('Electronics', 'Fashion')
AND Price BETWEEN 3000 AND 60000
AND Rating > 4.2
AND Stock > 0
ORDER BY Rating DESC;
SELECT *
FROM Products
WHERE Stock > 0
AND Category <> 'Furniture'
ORDER BY Price DESC
LIMIT 3;
SELECT
    MIN(Price) AS Minimum_Price,
    MAX(Price) AS Maximum_Price,
    AVG(Price) AS Average_Price,
    SUM(Stock) AS Total_Stock
FROM Products
WHERE Category = 'Electronics'
AND Discount IS NOT NULL;
SELECT *
FROM Products
WHERE (ProductName LIKE 'S%'
OR ProductName LIKE '%Laptop')
AND Stock <> 0;
UPDATE Products
SET Price = Price * 1.10
WHERE Category = 'Electronics'
AND Rating > 4.4
AND (Discount IS NULL OR Discount < 10);
DELETE FROM Products
WHERE Stock = 0
OR (Rating < 4.0 AND Price < 1500);

CREATE TABLE Patients (
    PatientID INT PRIMARY KEY,
    PatientName VARCHAR(100),
    Age INT,
    Disease VARCHAR(50),
    BillAmount DECIMAL(10,2),
    Status VARCHAR(20),
    DischargeDate DATE NULL);
INSERT INTO Patients
(PatientID, PatientName, Age, Disease, BillAmount, Status, DischargeDate)
VALUES
(201, 'Arun', 25, 'Fever', 5000, 'Paid', '2026-12-10'),
(202, 'Priya', 45, 'Diabetes', 25000, 'Pending', NULL),
(203, 'Karthik', 60, 'Heart Disease', 85000, 'Pending', NULL),
(204, 'Divya', 32, 'Fever', 4500, 'Paid', '2026-12-12'),
(205, 'Ravi', 55, 'Diabetes', 35000, 'Paid', '2026-12-14'),
(206, 'Meena', 28, 'Asthma', 12000, 'Pending', NULL),
(207, 'Suresh', 65, 'Heart Disease', 95000, 'Paid', '2026-12-15'),
(208, 'Kavya', 19, 'Fever', 3000, 'Pending', NULL),
(209, 'Rajesh', 48, 'Asthma', 18000, 'Paid', '2026-12-16'),
(210, 'Anitha', 38, 'Diabetes', 28000, 'Pending', NULL);
SELECT *
FROM Patients
WHERE Age BETWEEN 25 AND 60
AND Disease IN ('Diabetes', 'Asthma')
AND Status = 'Pending'
AND DischargeDate IS NULL;
SELECT
    PatientName AS Patient,
    BillAmount AS Outstanding_Amount
FROM Patients
WHERE Status = 'Pending'
ORDER BY BillAmount DESC
LIMIT 3;
SELECT
    SUM(BillAmount) AS Total_Pending_Amount,
    AVG(BillAmount) AS Average_Pending_Amount,
    MAX(BillAmount) AS Highest_Pending_Amount,
    COUNT(*) AS Number_Of_Patients
FROM Patients
WHERE Status = 'Pending'
AND DischargeDate IS NULL;
SELECT *
FROM Patients
WHERE PatientName LIKE '_a%'
AND Disease NOT IN ('Fever', 'Asthma')
ORDER BY Age DESC;
UPDATE Patients
SET BillAmount = BillAmount * 0.85
WHERE Age >= 60
AND Status = 'Pending'
AND DischargeDate IS NULL;
INSERT INTO Patients
(PatientID, PatientName, Age, Disease, BillAmount, Status, DischargeDate)
VALUES
(211, 'Nandhini', 42, 'Diabetes', 32000, 'Pending', NULL);
SELECT *
FROM Patients
WHERE Status = 'Pending'
ORDER BY BillAmount DESC;
CREATE TABLE FoodOrders (
    OrderID INT PRIMARY KEY,
    CustomerName VARCHAR(100),
    Restaurant VARCHAR(100),
    Amount DECIMAL(10,2),
    DeliveryFee DECIMAL(10,2),
    Status VARCHAR(20),
    Rating DECIMAL(2,1) NULL
);
INSERT INTO FoodOrders
(OrderID, CustomerName, Restaurant, Amount, DeliveryFee, Status, Rating)
VALUES
(301, 'Arun', 'Pizza Hub', 850, 40, 'Delivered', 4.5),
(302, 'Priya', 'Burger King', 450, 30, 'Delivered', 4.2),
(303, 'Kavin', 'Spice Kitchen', 1200, 50, 'Cancelled', NULL),
(304, 'Divya', 'Pizza Hub', 950, 40, 'Delivered', 4.8),
(305, 'Ravi', 'Royal Biryani', 650, 35, 'Pending', NULL),
(306, 'Meena', 'Burger King', 300, 25, 'Delivered', 3.8),
(307, 'Suresh', 'Spice Kitchen', 1500, 60, 'Delivered', 4.9),
(308, 'Kavya', 'Royal Biryani', 750, 35, 'Cancelled', NULL),
(309, 'Rajesh', 'Pizza Hub', 1800, 70, 'Delivered', 4.7),
(310, 'Anitha', 'Spice Kitchen', 550, 30, 'Pending', NULL);
SELECT *
FROM FoodOrders
WHERE Amount BETWEEN 500 AND 1500
AND Status = 'Delivered'
AND Rating >= 4.5
AND Restaurant <> 'Burger King';
SELECT
    CustomerName,
    Restaurant,
    (Amount + DeliveryFee) AS Total_Payable
FROM FoodOrders
WHERE Status = 'Delivered'
ORDER BY Total_Payable DESC
LIMIT 3;
SELECT
    SUM(Amount + DeliveryFee) AS Total_Revenue,
    AVG(Amount) AS Average_Order_Amount,
    MAX(Amount) AS Maximum_Order_Amount,
    COUNT(*) AS Number_Of_Delivered_Orders
FROM FoodOrders
WHERE Restaurant IN ('Pizza Hub', 'Spice Kitchen')
AND Status = 'Delivered';
SELECT *
FROM FoodOrders
WHERE (Restaurant LIKE 'P%'
OR Restaurant LIKE '%Kitchen')
AND Rating IS NOT NULL
AND DeliveryFee > 30
ORDER BY Rating DESC, Amount ASC;
UPDATE FoodOrders
SET DeliveryFee = 0
WHERE Status = 'Delivered'
AND Amount > 1000
AND Rating > 4.5;
DELETE FROM FoodOrders
WHERE Status = 'Cancelled'
AND Rating IS NULL
AND Amount < 1000;
CREATE TABLE MovieBookings (
    BookingID INT PRIMARY KEY,
    MovieName VARCHAR(100),
    Genre VARCHAR(50),
    Tickets INT,
    TicketPrice DECIMAL(10,2),
    PaymentMode VARCHAR(30),
    Status VARCHAR(20),
    Rating DECIMAL(2,1) NULL
);
INSERT INTO MovieBookings
(BookingID, MovieName, Genre, Tickets, TicketPrice,
 PaymentMode, Status, Rating)
VALUES
(401, 'Leo', 'Action', 4, 250, 'UPI', 'Confirmed', 4.5),
(402, 'Jailer', 'Action', 2, 300, 'Card', 'Confirmed', 4.7),
(403, 'Good Night', 'Comedy', 3, 180, 'Cash', 'Cancelled', NULL),
(404, 'Vikram', 'Action', 5, 280, 'UPI', 'Confirmed', 4.9),
(405, 'Love Today', 'Romance', 2, 200, 'UPI', 'Pending', NULL),
(406, 'Doctor', 'Comedy', 6, 220, 'Card', 'Confirmed', 4.3),
(407, 'Master', 'Action', 1, 250, 'Cash', 'Confirmed', 4.1),
(408, 'Dada', 'Romance', 4, 190, 'Card', 'Pending', NULL),
(409, 'Don', 'Comedy', 3, 210, 'UPI', 'Confirmed', 4.2),
(410, 'Kaithi', 'Thriller', 5, 260, 'UPI', 'Confirmed', 4.8);
SELECT *
FROM MovieBookings
WHERE Status = 'Confirmed'
AND Genre IN ('Action', 'Thriller')
AND Tickets BETWEEN 2 AND 5
AND TicketPrice > 200
AND PaymentMode <> 'Cash';
SELECT
    MovieName,
    Tickets,
    TicketPrice,
    (Tickets * TicketPrice) AS Total_Amount
FROM MovieBookings
WHERE Status = 'Confirmed'
ORDER BY Total_Amount DESC
LIMIT 3;
SELECT
    SUM(Tickets) AS Total_Tickets_Sold,
    SUM(Tickets * TicketPrice) AS Total_Booking_Revenue,
    AVG(TicketPrice) AS Average_Ticket_Price,
    MIN(TicketPrice) AS Minimum_Ticket_Price,
    MAX(TicketPrice) AS Maximum_Ticket_Price
FROM MovieBookings
WHERE Status = 'Confirmed'
AND PaymentMode IN ('UPI', 'Card');
SELECT *
FROM MovieBookings
WHERE (MovieName LIKE '%a%'
OR CHAR_LENGTH(MovieName) = 3)
AND Rating IS NOT NULL
AND Genre <> 'Romance'
ORDER BY Rating DESC;
UPDATE MovieBookings
SET TicketPrice = TicketPrice * 0.80
WHERE Status = 'Confirmed'
AND Tickets >= 4
AND PaymentMode = 'UPI'
AND Rating > 4.5;
INSERT INTO MovieBookings
(BookingID, MovieName, Genre, Tickets, TicketPrice,
 PaymentMode, Status, Rating)
VALUES
(411, 'Amaran', 'Action', 3, 280, 'UPI', 'Pending', NULL);
SELECT
    BookingID,
    MovieName,
    Genre,
    Tickets,
    TicketPrice,
    PaymentMode,
    Status,
    Rating,
    (Tickets * TicketPrice) AS Total_Amount
FROM MovieBookings
WHERE Status = 'Pending'
AND (Tickets * TicketPrice) > 500
ORDER BY Total_Amount DESC;
