# FirstNumber = int(input("Enter a First number: "))
# SecondNumber = int(input("Enter a Second number: "))
# operator = input("Enter a operator:")
# if( operator == "+"):
#     sum = FirstNumber + SecondNumber
#     print("Addition of two number is :" ,sum)
# elif (operator == "-"):
#      sub = FirstNumber - SecondNumber 
#      print("Substraction of two number is:" ,sub)  
# elif (operator == "*"):
#      mul = FirstNumber * SecondNumber 
#      print("Multiplication of two  of two number is:" ,mul)
# elif (operator == "/"):
#      div = FirstNumber / SecondNumber 
#      print("Division of two  of two number is:" ,div)
# elif (operator == "%"):
#      mod = FirstNumber % SecondNumber 
#      print("Modulus of two  of two number is:" ,mod)
# elif (operator == "//"):
#      floor = FirstNumber // SecondNumber 
#      print("Floor Division of two  of two number is:" ,floor)
# else:
#      print("Invalid Choice...")     
  
def calculator():
  print("----------Welcome to Calculator---------- ")
  while True:
        operation =int(input ("Enter 1 For Addition \n 2 For Substraction \n 3 For Multiplication \n 4 For Division \n 5 For Modulus \n 6 For Floor \n 7 For Exit\n "))
        if operation == 1:
           firstNumber = int(input("Enter First number : ")) 
           secondNumber = int(input("Enter Second number : ")) 
           sum = firstNumber + secondNumber
           print("Addition of two number is: " , sum)
        elif operation == 2:
           firstNumber = int(input("Enter First number : ")) 
           secondNumber = int(input("Enter Second number : ")) 
           sub = firstNumber - secondNumber
           print("Substraction of two number is: " , sub)
        elif operation == 3:
           firstNumber = int(input("Enter First number : ")) 
           secondNumber = int(input("Enter Second number : ")) 
           mul = firstNumber * secondNumber
           print("Multiplication of two number is: " , mul)
        elif operation == 4:
           firstNumber = int(input("Enter First number : ")) 
           secondNumber = int(input("Enter Second number : ")) 
           div = firstNumber / secondNumber
           print("Division of two number is: " , div)
    
        elif operation == 5:
           firstNumber = int(input("Enter First number : ")) 
           secondNumber = int(input("Enter Second number : ")) 
           mod = firstNumber % secondNumber
           print("Modulus of two number is: " , mod)
        elif operation == 6:
           firstNumber = int(input("Enter First number : ")) 
           secondNumber = int(input("Enter Second number : ")) 
           floor = firstNumber // secondNumber
           print("Floor of two number is: " , floor)
        elif operation == 7:
             print("End the program! See you later... \n")
             break
        else:
            print("Invalid Choice")  
calculator()               
        
        
    
      
          


 



