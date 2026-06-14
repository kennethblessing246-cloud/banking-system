def banking():
     A= input("enter your pin:")
     Balance=100000
     if A=="1234":
         while True:
           print("1","Bank Balance")
           print("2","Withdraw")
           print("3","Deposit")
           print("4","Exit")
           B=input("choose a option(1-4):")
           if B=="1":
              print("Bank balance:",Balance)
           elif B=="2":
              C=int(input("Enter the amount:"))
              if C<= Balance:
               C=Balance-C
               print("your current saving:",C)
              else:
               print("insufficient fund")
         
           elif B=="3":
              E=int(input("Enter the amount to deposit:"))
              E= E+Balance
              print("your current saving:",E)
           else:
              print("Thank you!")
              break
     
     else:
       print("Please enter the pin correctly")
     

     
banking()

         
         
        

