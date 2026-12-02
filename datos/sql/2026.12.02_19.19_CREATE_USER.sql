CREATE USER 'finest'@'localhost' IDENTIFIED BY '1234test';
GRANT ALL PRIVILEGES ON proyecto_api.* TO 'finest'@'localhost';
FLUSH PRIVILEGES;