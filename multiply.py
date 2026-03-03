#Courtney and Anna
#P1 Project File
# Section 004
# 3/3/26

#Description: Accept two numbers and return the product
def multiplyTwoNumbers(iNum1,iNum2):
    #Multiply and return the result
    return iNum1*iNum2

#Define variables
bContinue = True

#Receiving and verifying the first number
while bContinue == True :
    try :
        iNumber1 = int(input("Enter the first number: "))
        bContinue = False
    except : 
        print("Please enter a valid whole number.")

#Define variables
bContinue = True

#Receiving and verifying the second number
while bContinue == True :
    try :
        iNumber2 = int(input("Enter the second number: "))
        bContinue = False
    except : 
        print("Please enter a valid whole number.")

# Call function
print(multiplyTwoNumbers(iNumber1, iNumber2))