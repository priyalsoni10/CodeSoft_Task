import random
alpha_letters = [ 'a','b','c','d','e','f','g','h','i','j','k','l','m','n','o', 'p','q','r',
    's','t','u','v','w','x' , 'y','z'
    'A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R',
    'S','T','U','V','W','X' , 'Y','Z'
    ]
digits = [ '0' ,'1' ,'2' ,'3' ,'4' ,'5' ,'6' ,'7' ,'8' ,'9'
]
special_char = ['!','@','#','%','$','^','&','*','(',')',
           '[',']','{','}','/','?','<','>'
           ]
print("----------Welcome to Password Generator----------")
let = int(input("Enter the number of letters you want to generate : "))
sym = int(input("Enter the number of symbols you want to generate : "))
num = int(input("Enter the number of digits you want to generate : "))
genPassword = []
for  i in range(1,let+1):
    i = random.choice(alpha_letters) 
    genPassword += i
# print(genPassword)     
for  i in range(1,sym+1):
    i = random.choice(special_char) 
    genPassword += i
# print(genPassword)     
for  i in range(1,num+1):
    i = random.choice(digits) 
    genPassword += i
# print(genPassword)  
random.shuffle(genPassword)  
# print(genPassword)
password = ""
for i in genPassword:
    password += i
print(password)    



