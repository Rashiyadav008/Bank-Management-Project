"""Bank account
Deposit and withdraw money from a bank account
details
update details
delete account"""

import json
import random
import string
from pathlib import Path



class Bank:
    
    database ='data.json'
    data = []
    
    try:
        if Path(database).exists():
            with open(database,'r') as fs:
                data=json.loads(fs.read())
        else:
            print("No such file exists")
    except Exception as err:
        print(f"An exception occurred as {err}")
    
    
    
    @classmethod
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(Bank.data))
        
    
    
    @classmethod
    def __accountgenerate(cls):
        alpha= random.choices(string.ascii_letters,k=3)
        num=random.choices(string.digits,k=3)
        spchar= random.choices("!@#$%^&*+",k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)
    
    
    
    def Createaccount(self):
        info ={
            "name":input("Tell your name:"),
            "age":int(input("Tell your age:")),
            "email":input("Tell your email:"),
            "pin":int(input("Tell your 4 number pin:")),
            "accountNo.": Bank.__accountgenerate(),
            "balance": 0                    
        }
        if info["age"]<18 or len(str(info['pin']))!=4:
            print("Sorry, you can not create an account")
        else:
            print("Account has been created successfully")
            for i in info:
                print(f"{i}:{info[i]}")
            print("Please note down your account number")
            
            Bank.data.append(info)
            self.__update()
    
    
    
    def Deposit(self):
        acc =input("Tell your account number:")
        pin =int(input("Tell your pin:"))
        
        userdata=[i for i in Bank.data if i['accountNo.'] == acc and i['pin']==pin]
        
        if userdata == False:
            print("Sorry no data found")
        else:
            amount = int(input("How much you want to deposit:"))
            if amount>10000 or amount<0:
                print("Sorry, the amount is too much. You can deposit below 10000 and above 0")
            else:
                userdata[0]['balance']+=amount
                Bank.__update()
                print("Amount has been deposited successfully")                
    
    
    
    def Withdraw(self):            
        acc=input("Tell your account number:")
        pin=int(input("Tell your pin:"))
        
        userdata=[i for i in Bank.data if i['accountNo.'] == acc and i['pin']==pin]
        
        if userdata == False:
            print("Sorry no data found")
        else:
            amount = int(input("How much you want to withdraw:"))
            if amount>userdata[0]['balance'] or amount<0:
                print("Sorry,You don't have that much money. You can withdraw below your balance and above 0")
            else:
                userdata[0]['balance']-=amount
                Bank.__update()
                print("Amount has been withdrawn successfully")
    
    
    
    def Details(self):
        acc=input("Tell your account number:")
        pin=int(input("Tell your pin:"))
        
        userdata=[i for i in Bank.data if i['accountNo.'] == acc and i['pin']==pin]
        
        print("Your details are \n")
        for i in userdata[0]:
            print(f"{i}:{userdata[0][i]}")
            
    
    def UpdateDetails(self):
        acc=input("Tell your account number:")
        pin=int(input("Tell your pin:"))
        
        userdata=[i for i in Bank.data if i['accountNo.'] == acc and i['pin']==pin]
        
        if userdata == False:
            print("Sorry no data found")
        else:
            print("You cannot change the age, account number and balance")
            
            print("Fill the details you want to update or leave it blank")
            
            newdata={
                "name":input("Tell your new name or press enter to skip:"),
                "email":input("Tell your new email or press enter to skip:"),
                "pin":input("Tell your new 4 number pin or press enter to skip:")
            }
            
            if newdata['name']=="":
                newdata['name']=userdata[0]['name']
            if newdata['email']=="":
                newdata['email']=userdata[0]['email']
            if newdata['pin']=="":
                newdata['pin']=userdata[0]['pin']
            
            newdata['age']=userdata[0]['age']
            newdata['accountNo.']=userdata[0]['accountNo.']
            newdata['balance']=userdata[0]['balance']
            
            if type(newdata['pin'])==str:
                newdata['pin']=int(newdata['pin'])
                
            for i in newdata:
                if newdata[i]==userdata[0][i]:
                    continue
                else:
                    userdata[0][i]=newdata[i]
            
            Bank.__update()
            print("Details have been updated successfully")
            
            
    
    def Deleteaccount(self):
        acc=input("Tell your account number:")
        pin=int(input("Tell your pin:"))  
        
        userdata=[i for i in Bank.data if i['accountNo.'] == acc and i['pin']==pin]
        
        if userdata == False:
            print("Sorry no data found")
        else:
            check = input("Are you sure you want to delete your account? (y/n):")
            if check.lower()=='y':
                index= Bank.data.index(userdata[0])
                Bank.data.pop(index)
                Bank.__update()
                print("Account has been deleted successfully")
            else:
                print("Account deletion cancelled")
                      
               
user=Bank()
print("Press 1 for creating an account")
print("Press 2 for depositing money")
print("Press 3 for withdrawing money")
print("Press 4 for details")
print("Press 5 for updating details")
print("Press 6 for deleting account")

check=int(input("Tell your response:"))

if check==1:
    user.Createaccount()

if check==2:
    user.Deposit()
    
if check==3:
    user.Withdraw()
    
if check==4:
    user.Details()

if check==5:
    user.UpdateDetails()
if check==6:
    user.Deleteaccount()
    
"streamlit is used to create frontend for this project. You can run the streamlit file to see the frontend"
