mysql -uroot -proot
create database db17;

use db17;

show tables;

create table products(
    pid int primary key,
    pname varchar(50) not null,
    price float not null,
    category varchar(32) not null,
    rating float not null
);