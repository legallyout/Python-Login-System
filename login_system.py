username = input("Username: ")
password = input("Password: ")
age = input("Age: ")
membership = input("Do you have a membership? -> ").lower() == "yes"

age = int(age)

if membership == True:
    print("Membership: Yes")

if username == "admin" and password == "python123" and age >= 18 and membership:
    print("Login successful!")

else:
    print("Login failed. \nBecause: ")

if username != "admin":
    print("Invalid username...")

if password != "python123":
    print("Invalid password...")

if age < 18:
    print("You must be 18 or older...")

if membership != True:
    print("No membership...")
