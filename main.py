from getpass import getpass
#--------------
#Simple Login System
#---------------

#Predifined username and password
 #correct_username = "admin"
 #correct_password = "1234"
# USe of Multiple user using Dictionary
users={
    "admin": "1234",
    "user1": "pass1",
    "test": "1111"
}



#--------------------------------------------------
# Login System with 3 Attempts  and LogIn Function
#---------------------------------------------------
def login ():
  attempts = 3 # number of tries

  while attempts > 0:
   # TAke user Input
    username = input("Enter username:")
    password = getpass("Enter Password:")   #password = input("Enter password")

#Check Login
    #if username == correct_username and password == correct_password:
    if username in users and users[username] == password:
        print("Login Successfull ✅.")
        return True   #Login Success 
        # break #stop loop after success

    else:
        attempts -= 1
        print(" ❌ Invalid username and password")
        print("Attempts left:",attempts)
  if attempts == 0:
    print("Account blocked 🚫")
    return False  #Login failed
#---------------------------
# Grade System After Login
#------------- -------------

def grade_system ():
    try:
         marks = int(input("Enter Your Marks:"))
    except:
        print("Invalid Input")
        return
    if marks >= 90:
            print("Grade : A")
    elif marks >= 75:
            print("Grade : B")
    elif marks >= 60:
            print('Grade : C')
    elif marks >= 40:
            print('Grade : D')
    else:
            print("Grade : Fail")
# -------------------------------
# MAIN FUNCTION
# -------------------------------

def main ():
     if login(): #call Login Function
          grade_system() #only runs if login success
          
# Run program
main()