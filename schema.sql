CREATE DATABASE IF NOT EXISTS pythonlogin;
USE pythonlogin;

CREATE TABLE accounts (
    id               INT          PRIMARY KEY AUTO_INCREMENT,
    username         VARCHAR(50)  NOT NULL,
    password         VARCHAR(255) NOT NULL,
    email            VARCHAR(100) NOT NULL,
    activation_token VARCHAR(64),
    is_active        TINYINT(1)   NOT NULL DEFAULT 0
);
