# import project_pkg.calculation
#from calculation import addition,division,multiplication
# from calculation import addition
# from calculation import division
# from calculation import multiplication
# from calculation import *
import config
from project_pkg import   test
from project_pkg import calculation

calculation.addition(10,20)
calculation.multiplication(10,20)
calculation.division(20,5)

Username = config.USERNAME
Password = config.PASSWORD

# print("Username is",Username)
# print("Password is",Password)

# import mysql.connector

# mydb = mysql.connector.connect(
#   host="localhost",
#   user=config.Username,
#   password=config.Password
# )

# print(mydb)