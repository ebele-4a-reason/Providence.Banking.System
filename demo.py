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


def load_data():
  try:
    with open(DATA_FILE, "r", encoding="utf-8") as file:
     data = json.load(file)
    return data

  except FileNotFoundError:
    return {}
    
  except json.JSONDecodeError:
    print("File contains invalid JSON.")
    sys.exit()

  except OSError:
    print("File cannot be opened")
    sys.exit()
    
def save_data(data):
  try:
    with open(DATA_FILE, "w", encoding="utf-8") as file:
      json.dump(data, file, indent=4)
  
  except PermissionError:
    print("Permission denied.")

  except FileNotFoundError:
    print("File path not found.")

  except IsADirectoryError:
    print("The specified path is a directory.")

  except TypeError:
    print("Data cannot be converted to JSON.")

  except OSError:
    print("An operating-system error occurred.")

def greet():
  print("===============================")
  print(f"Welcome to {BANK_NAME}")
  print("===============================")

def show_menu():
  print("\n=========================Main Menu==========================")
  print("1.Create Account\n2.Login\n3.About Providence Bank\n9.Exit")
  print("============================================================")

def main():
  greet()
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
          print(f"Thank you for using {BANK_NAME}")
          sys.exit()
        case _:
          print("Invalid option")
      
    except ValueError:
      print("Enter a valid option")
      
      
if __name__ ==  "__main__":
  main()
