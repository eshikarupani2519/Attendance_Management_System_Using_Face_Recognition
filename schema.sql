CREATE DATABASE IF NOT EXISTS face_recognition;
USE face_recognition;
CREATE TABLE IF NOT EXISTS regteach (
    fname VARCHAR(100) NOT NULL,           -- first name
    lname VARCHAR(100) NOT NULL,           -- last name
    contact VARCHAR(15) NOT NULL,          -- contact number
    email VARCHAR(150) NOT NULL UNIQUE,    -- email must be unique
    security_q VARCHAR(100) NOT NULL,      -- security question
    security_a VARCHAR(100) NOT NULL,      -- security answer
    password VARCHAR(100) NOT NULL         -- password
);
CREATE TABLE student (
  Student_ID int auto_increment PRIMARY KEY,
  Name VARCHAR(50),
  Department VARCHAR(50),
  Course VARCHAR(50),
  Year VARCHAR(10),
  Semester VARCHAR(10),
  Division VARCHAR(10),
  Gender VARCHAR(10),
  DOB VARCHAR(20),
  Mobile_No VARCHAR(20),
  Address VARCHAR(100),
  Roll_No VARCHAR(20),
  Email VARCHAR(50),
  Teacher_Name VARCHAR(50),
  PhotoSample VARCHAR(10)
);
CREATE TABLE IF NOT EXISTS stdattendance (
    std_id INT PRIMARY KEY,
    std_roll_no VARCHAR(20) NOT NULL,
    std_name VARCHAR(100) NOT NULL,
    std_time VARCHAR(20) NOT NULL,
    std_date DATE NOT NULL,
    std_attendance VARCHAR(20) NOT NULL
);

select * from student;