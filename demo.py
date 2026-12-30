#!/usr/bin/env python3

# Project Name | Providence Banking System
# Developer ¦ Ebele
# Github ¦ ebele-4a-reason

"""
Providence Bank 
A python-based banking simulation
"""

import datetime
import decimal
import hashlib
import secrets
import os
import json
import random
import sys

BANK_NAME = "Providence Bank"
CURRENCY = "NGN"
DATA_FILE = "providence_data.json"
MAX_PASSWORD_ATEMPT = 5
MIN_AMOUNT = 5000

def greet():
  print("===============================")
  print("Welcome to Providence Bank")
  print("===============================")
greet()

def show_menu():
  print("\n=========================Main Menu==========================")
  print("1.Create Account\n2.Login\n3.About Providence Bank\n9.Exit")
  print("============================================================")

def main():
  while True:
    show_menu()
    try:
      choice = int(input("Enter your choice: "))

      match choice:
        case 1:
          print("Create Account")
        case 2:
          print("Login")
        case 3:
          print("About")
        case 9:
          print("Thak u")
        case _:
          print(invalid)
      
    except ValueError:
      print("Enter a valid option")
      continue
main()
    
  
    
    
  
