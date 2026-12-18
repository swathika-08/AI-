CREATE DATABASE Day2_Practise;
USE Day2_Practise;
CREATE TABLE students (RollNo INT,Name VARCHAR(50),Age INT,Department VARCHAR(30),Marks INT);
INSERT INTO students VALUES(101,"Arun",18,"CSE",85);
INSERT INTO students VALUES(102,"Priya",19,"ECE",92);
INSERT INTO students VALUES(103,"Kavin",18,"IT",76);
INSERT INTO students VALUES(104,"Divya",20,"CSE",88);
INSERT INTO students VALUES(105,"Ravi",19,"ECE",92);
SELECT DISTINCT Department FROM students;
SELECT * FROM students ORDER BY Age ASC;
SELECT Name,Marks FROM students ORDER BY Marks DESC;
SELECT * FROM students LIMIT 3;
SELECT Name FROM students WHERE Age>18;
SELECT Department,COUNT(*) FROM students GROUP BY Department;
SELECT Department,COUNT(*) FROM students GROUP BY Department HAVING COUNT(*) >1;
SELECT COUNT(*) FROM students;
SELECT SUM(Marks) FROM students;
SELECT AVG(Marks) FROM students;
SELECT MAX(Marks) FROM students;
SELECT MIN(Marks) FROM students;
SELECT MAX(Marks),MIN(Marks) FROM students;
CREATE TABLE Departments (DeptID INT PRIMARY KEY,DeptName VARCHAR(50));
CREATE TABLE StudentDetails (RollNo INT PRIMARY KEY, Name VARCHAR(50),DeptID INT , FOREIGN KEY(DeptID) REFERENCES Departments (DeptID));
INSERT INTO Departments VALUES(1,"CSE");
INSERT INTO Departments VALUES(2,"ECE");
INSERT INTO Departments VALUES(3,"IT");
INSERT INTO StudentDetails VALUES(101,"Thanusri",1);
INSERT INTO StudentDetails VALUES(102,"Leenasri",2);
INSERT INTO StudentDetails VALUES(103,"Ashna",3);
INSERT INTO StudentDetails VALUES(101,"kavitha",1);
/* The error is duplicate entry for the key RollNO */
INSERT INTO StudentDetails VALUES(104,"Kavitha",4);
/* The error is that we cannot update the values of the foreign key */
SELECT Department,AVG(Marks) FROM students GROUP BY Department HAVING AVG(Marks)>80;

