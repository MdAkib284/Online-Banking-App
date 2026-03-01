import math
print("Welcome to the online banking application")
def signin():
  global name # username
  global pin # password
  global cb # current balance
  name = str(input("Please Create Your Username"))
  pin = str(input("Please Create Your 6 Digits Pin"))
  if len(pin) == 6:
    pin = pin
  else:
    print("The Pin Has To Be In 6 Digits")
    newpin = str(input("Please Create Your 6 Digits Pin"))
    if len(newpin) != 6:
      print("The Pin Has To Be In 6 Digits")
      signin()
    else:
      pin = newpin
  print("Thanks for creating your bank account")

def forgetpin():
  recoverpin = str(input("Plese Create Your New 6 Digits Pin"))
  if len(recoverpin) != 6:
    print("The Pin Has To Be In 6 Digits")
    forgetpin()
  else:
    print("The New Pin Has Been Stored, Please Log In")
    pin = recoverpin
    login()
#----------------------------------------------------------------------------------------
def depositinterest(p, r, t):
  # A = pe^(rt) which is the formula for calculating the comound intrest
  p = float(p)
  r = float(r)
  t = float(t)
  rt = r * t
  e = math.exp(rt)
  # calculation
  a = p * e # future value of your investment
  return a

def login():
  # make1 represents username
  # pin1 represents user's pin
  name1 = str(input("Please enter your username"))
  pin1 = str(input("Please enter your pin"))
  # check if the name and pin matched
  if name1 == name and pin1 == pin:
    print("Welcome to the online banking application" + " " + name)
    print("Please choose the menu down here")
    listmenu = ["1-Deposit","2-Withdraw","3-Transfer","4-Check Balance","5-Deposit interest rate","6-Calculate compound interest"]
    for b in listmenu:
      print(b)
    choose = int(input("Please enter the number of your chose"))
    d = 0 # d represent deposit
    w = 2 # w represent withdraw
    cb = 0 # cb represent current balance
    if choose == 1:
      d = int(input("Enter the amount of your deposit"))
      cb = d
      print("Your current balance is" +" "+ str(cb))
    elif choose == 2:
      w = int(input("Enter the amount of money that you want to withdraw"))
      if w > cb:
        print("Your current balance is not sufficient for this transaction")
        login()
      else:
        cb = d-w
        print(str(w) +" "+ "has been withdraw from your account" +" "+ "and your current balance is" +" "+ str(cb))
    elif choose == 3:
      dest = str(input("Please enter the account number of your destination in 8 digits"))
      if len(dest) == 8:
        amount = int(input("Please enter the amount of money that you want to transfer"))
        if amount > cb:
          print("Your current balance is not sufficient for this transaction")
          login()
        else:
          cb = d - amount
          print("The transaction of" + " " + str(amount) + " " + "has been transfered to" + " " + str(dest) + " " + " your current balance is" + str(cb))
    elif choose == 4:
      print("Your current balance is" +" " + str(cb))
    elif choose == 5:
      if d > 50000:
        rate = 3
      elif d > 30000:
        rate = 2
      else:
        rate = 1.5
      print("Your current deposit interest rate is" +" "+ str(rate) + " %")
    elif choose == 6:
      listoption = ["1-Calculate your deposit compound intrest based on your CB","2-Calculate your deposit compound intrest based on your deposit input"]
      for n in listoption:
        print(n)
      choice = int(input("Please enter your choice from the option above"))
      if choice == 1:
        timing = str(input("How many years you want to invest your money"))
        if d > 50000:
          ratex = 3/100
      elif d > 30000:
        ratex = 2/100
      else:
        ratex = 1.5/100
      print("Your current balance in" + " " + "years will be")
      print(depositinterest(cb,ratex,timing))
    elif choice == 2:
      timing1 = str(input("How many years you want to invest your money"))
      money = str(input("Please enter the amount of money yor would like to deposit"))
      money = int(money)
      if d > 50000:
          ratex = 3/100
      elif d > 30000:
        ratex = 2/100
      else:
        ratex = 1.5/100
      print("Your current balance in" + " " + "years will be")
      print(depositinterest(money,ratex,timing))
    else:
      print("Option is not available, back to main menu")
      login()
#------------------------------------------------------------------------------------
  else:
    print("Either of your username or pin is wrong, did you create your account?")
    list1 = ["1-yes","2-no"]
    for i in list1:
      print(i)
    inp = int(input("Enter your choice below"))
    if inp ==1:
      list2 = ["1-Do you want to attempt to log in again?", "2-You forgot your pin"]
      for e in list2:
        print(e)
      theanswer = str(input("Please enter you choice"))
      theanswer = int(theanswer)
      if theanswer == 1:
        login()
      elif theanswer == 2:
        forgetpin()
      else:
        print("Option is not available")
        login()
    elif inp == 2:
      print("Please create your account")
      signin()
  exit()
#-----------------------------------------------------------------------------------
def mainmenu():
  optionone = int(input("Choose 1 to sign in and choose 2 to log in"))
  if optionone == 1:
    signin()
  elif optionone == 2:
    login()
  else:
    print("Option is not available")
    mainmenu()
  exit()

def exit():
  answer = str(input("Do you still want to conduct transaction Yes or No"))
  if answer == "Yes":
    login()
  elif answer == "N0":
    print("Thank you for using this app")
  else:
    print("Option is not available")
    mainmenu()

mainmenu()


