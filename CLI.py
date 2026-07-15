def add_income():
    with open("expense.txt","a") as f:
        category=input("Enter income category : ")
        amount=int(input("Enter income amount : "))
        f.write(f"Income,{category},{amount}\n")

def add_expense():
    with open("expense.txt","a") as f:
        category=input("Enter expense category: ")
        expense=int(input("Enter your expenses: "))
        
        f.write(f"Expense,{category},{expense}\n")
        

def view_transaction():
    with open("expense.txt", "r") as f:
        for line in f:
            line=line.strip()
            data=line.split(",")
            
            transaction_type , category , amount = data
             
            print("Type    : ",transaction_type)
            print("Category: ",category)
            print("Amount  : ",amount)
            print()

def show_summary():
    with open("expense.txt", "r") as f:
        total_income=0
        total_expense=0

        for line in f:
            line=line.strip()
            data=line.split(",")

            transaction_type , category, amount = data

            if transaction_type=="Income":
                total_income=total_income+int(amount)
            elif transaction_type=="Expense":
                total_expense=total_expense+int(amount)
            else:
                print("no such type exist!!")

        balance=total_income-total_expense
        
        print("Total income: ",total_income)
        print("Total expense: ",total_expense)
        print("Balance: ",balance)                

def search_transaction():
    keyword=input("Serach Category: ")

    with open("expense.txt", "r") as f :

        found=False
        
        for line in f:
            line=line.strip()
            data=line.split(",")
        
            transaction_type,category,amount=data
            if keyword==category:
                found=True
                print(line)
    if found==False:
        print("There is no such data here!!")

def delete_transaction():
    keyword=input("Delete category: ")
    
    deleted=False
    remaining_data=[]
    
    with open("expense.txt", "r") as f:
        for line in f:
            line=line.strip()
            data=line.split(",")

            transaction_type,category,amount=data

            if keyword==category:
                deleted=True
            else:   
                remaining_data.append(line)
    
    with open("expense.txt","w") as f:
        for item in remaining_data:
            f.write(item + "\n")

    if deleted:
        print("Transaction deleted succesfully!")
    else:
        print("Data not found!!")

def edit_transaction():

    keyword=input("Search category: ")
    new_amount=input("Enter new amount: ")
   
    updated_data=[]
    edited =False

    with open("expense.txt", "r") as f:
        for line in f:
            line=line.strip()
            data=line.split(",")
            
            transaction_type , category , amount =data
            
            if keyword==category:
                updated_line=f"{transaction_type},{category},{new_amount}"
                updated_data.append(updated_line)
                edited=True
            else:
                updated_data.append(line)
    with open ("expense.txt", "w") as f:
        for item in updated_data:
            f.write(f"{item} + {"\n"}")
    
    if edited:
        print("Transaaction updated successfully")
    else:
        print("Category not found")
                
    
    with open("expense.txt", "w") as f:
        for item in updated_data:
            f.write(updated_data)

def category_summary():
    summary=input("Select category: ")
    
    total=0
    found=False
    
    with open ("expense.txt", "r") as f:
        
        for line in f:
            line=line.strip()
            data=line.split(",")

            transaction_type, category, amount=data
            
            if summary==category:
                found=True
                total+=int(amount)
    if found:
        print("Category:",summary)
        print("Total amonut:",total)
    else:
        print("No such category found")
        
while True:
    print("\n1.Add income: ")
    print("2.Add expense : ")
    print("3.View Transaction: ")
    print("4.Show summary: ")
    print("5.do you want to search category: ")
    print("6.Delete transaction:  ")
    print("7.Edit transaction:  ")
    print("8.Category Summary:  ")
    print("9.Do you want to exit: ")

    choice=input("Enter your chioces: ")

    if choice=="1":
        add_income()
    elif choice=="2":
        add_expense()
    elif choice=="3":
        view_transaction()
    elif choice=="4":
        show_summary()
    elif choice=="5":
        search_transaction()
    elif choice=="6":
        delete_transaction()
    elif choice=="7":
        edit_transaction()
    elif choice=="8":
        category_summary()
    elif choice=="9":
        break
    else:
        print("no such option!!")