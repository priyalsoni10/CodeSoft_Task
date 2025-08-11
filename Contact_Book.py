print("----------Welcome to Contact Book----------")
def contactBook():
    contact_book = {}
    numContact = int(input("Enter number of contact : "))
    for i in range(1, numContact + 1):
        Name = input("Enter the Name : ")
        Number =input("Enter the Number : ")
        contact_book[Name] = Number
    print("Contact Book are :  ",contact_book)
    while True:
        contact_Updation = int(input("Enter 1 For Add new contact \n 2 For View Contact Book" 
        "\n 3 For Search Contact \n 4 For Delete Contact \n 5 For Update Contact \n 6 For  Exit \n " ))
        if contact_Updation == 1 :
            addName = input("Enter the Name: ")
            addNumber = input("Enter the Number: ")
            contact_book[addName] = addNumber
            print(f"New Contact Name: {addName} and Number: {addNumber} has been added successfully... ")
        elif contact_Updation == 2:
            print("Contact Book are : ",contact_book) 
        if contact_Updation == 3:
            searchKeyValue = (input("Enter k for Key and v for Value :  ")) 
            if searchKeyValue == 'k':
               Name =input("Enter the  key for search : ")
               if Name in contact_book:
                   print(f"Key {Name} found successfully and  Value is :  {contact_book[Name]}")
               else:
                   print(f"Key {Name} not found !")  
            if searchKeyValue == 'v':
                    Number = input("Enter the value for search : ") 
                    match_name = []
                    for key , value in contact_book.items():
                        if value == Number:
                            match_name.append(key)
                        if match_name:
                            print(f"Value {Number} found successfully and Key is : {match_name}")
                        else:
                            print(f"Value {Number} not  found! ")  
        elif contact_Updation == 4:
            deleteKeyValue = (input("Enter k for Key and v for Value :  ")) 
            if deleteKeyValue  == 'k':
                Name = input("Enter a Contact name you want to delete:  ")
                Number = contact_book.pop(Name,None)
                if Number is not None:
                   print(f"Contact {Name} and his value {Number} has been delete successfully...")
                else :
                    print(f"Key {Name} not found")  
            if deleteKeyValue =='v':
                Number = input("Enter a Contact Number you want to delete : ")  
                match_name = []
                for key,value in contact_book.items():
                    if value == Number:
                        match_name.append(key)
                if match_name:        
                        for  key in  match_name:   
                           del contact_book[key]
                        print(f"Value {Number} found successfully and Key is : {match_name}")
                else:
                        print(f"Value {Number} not  found! ")  
        elif contact_Updation == 5:
            updateKeyValue = (input("Enter k for Key and v for Value and kv for both :  ")) 
            if updateKeyValue  == 'k':
                old_Name = input("Enter a Contact name you want to update:  ")
                if old_Name in contact_book:
                    newName = input("Enter the new name : ")
                    contact_book[newName] = contact_book.pop(old_Name)
                    print(f" Key name {old_Name} update successfully with new name {newName}")
                else:
                    print(f" Key name  {old_Name} not found...  ")    
            if updateKeyValue == 'v' :
                Name =input("Enter the Contact name  you want  to update:  ") 
                if Name in contact_book:
                    newNumber = input("Enter the contact number :  ") 
                    contact_book[Name]= newNumber
                    print(f"Key name {Name} and his new value {newNumber} has been update successfully...")
                else:
                    print(f"Key name {Name} not found...")    
            if updateKeyValue == 'kv':
                old_Name = input("Enter a Contact name you want to update:  ")
                if old_Name in contact_book:
                    newName = input("Enter the new name : ")
                    newNumber = input("Enter the new number : ")
                    del contact_book[old_Name]
                    contact_book[newName] = newNumber
                    print(f"Old contact detail {old_Name} successsfully update with new detail {newName} -> {newNumber}")
                else:
                    print(f"Key name {Name} not found...")  
        elif contact_Updation == 6:
            print("Exit the contact book ! See you soon...")
            break         
contactBook()




                          
