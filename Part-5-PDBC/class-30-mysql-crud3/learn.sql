create database dbfour;
use dbfour;

drop database dbfour;

create table employees(
    eid int,
    ename varchar(32),
    esal float
);

insert into employees
values
(101,'RG',45000.45);

insert into employees
values
(102,'SG',55000.45),
(103,'PG',65000.45),
(104,'Modi',75000.45);