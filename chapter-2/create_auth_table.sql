-- use the same db created from chapter 1
USE hacker_db;

CREATE TABLE auth_table(
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL
);