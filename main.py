books=[]
cmd_list=("list","search","register","delete","quit")




def list_cmd():
    if len(books) == 0:
        print("There is no book in the library")
    else:
        for book in books:
            print(f"[{books.index(book)+1}]:{book}")
            


def search_cmd():
    if len(books)==0:
        print("There is no book in the library:")
        return
    search_keyword=input("Enter the book name or keyword to search: ")
    
    
    for book in books:
        if search_keyword in book:
            print(f"{[books.index(book)+1]}:{book}")
        else:
            print(f"No book is found with this name or keyword.Try again!")
            return


def register_cmd():
    book_name=input("Enter the book name: ")
    books.append(book_name)
    print(f"{book_name} is added to the library:")
    list_cmd()
 

def delete_cmd():
    if len(books) == 0:
        print("There is not book to delete in the library")
        return
    book_name=input("Enter the book name to delete:")
    if not book_name in books:
        print(f"There is no book in the library named {book_name}.Try again!") 
        return
    books.remove(book_name)
    print(f"{book_name}  removed from the library.")  

while True:
    print("Welcome to my library")
    print("--------------------")
    print("#list")
    print("#search")
    print("#register")
    print("#delete")
    print("quit")
    print("---------------------")

    cmd = input("Choose one menu:")
    while not cmd in cmd_list:
         cmd = input("Choose one menu:")
    
    
    match cmd:
        case "list":
            list_cmd()
           
        case "search":
            search_cmd()
            
        case "delete":
            delete_cmd()
            
        case "register":
            register_cmd()
           
        case "quit":
            print("quitting from the app...")
            break
        
    