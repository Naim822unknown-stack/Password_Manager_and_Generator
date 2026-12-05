from cryptography.fernet import Fernet

'''
def write_key():
     key = Fernet.generate_key()
     with open("key.key", "wb") as key_file:
            key_file.write(key)'''



def load_key():
     file = open("key.key", "rb") 
     key = file.read()
     file.close()
     return key

key = load_key() 
fer = Fernet(key) 

# write_key()     

def veiw():
     with open("Password.txt", "r") as f:
          for line in f.readlines():
              data = line.rstrip()
              user, passaw = data.split("|")
              print("User:", user, " | password:", fer.decrypt(passw.encode()).decode) 

              
def add():

     name = input("Account Name:")
     pwd = input("Password:")

     with open("Password.txt", "a") as f:
          f.write(name + "|" + fer.encrypt(pwd.decode()) + "\n")

while True:
      mode = input("would you like to add a new password or view exiting ones (view, add), press q to quit?").lower()
      if mode == "q":
           break
      if mode == "view":      
            veiw()
      elif mode == "add":
          add()
      else:
           print("Invalid mode.")
           continue

