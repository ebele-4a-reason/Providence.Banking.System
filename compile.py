# Banking system buult with python
# GitHub ¦ ebele-4a-reason

# Display a Welcome Message
print("Welcome to Providence Bank")

# keep the program running while True
while True:
  
  # ask if user is a new or@@ existing user
  print("1.New User\n2.Existing User\n0.Exit")
  
  # handling ValueError
  try:
    option = int(input("Select an Option: "))
    
    #if user enters 1 the following block of code would be executed
    if option == 1:
      # welcome new user
      print("Welcome New User")
      while True:
        # asks user for name
        name = input("Enter your full name: ")
        if name =="":
          print("Name cannot be empty")
          continue
        else:
          while True:
              
            pass_word = input("Enter Password: ")
            if pass_word == "":
              print("Password cannot be empty")
              continue
            else:
              pass_word2 = input("Re-enter your Password: ")
              if pass_word != pass_word2:
                print("Passwords do not match")
              else:
                print("Password Confirmed✅")
                break
                
            
          break
      break
  except ValueError:
    print("Invalid Input! Enter a valid option")
  
