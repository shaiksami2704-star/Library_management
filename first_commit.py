import random

class Library:
    def __init__(self):
        pass
        
    students = {
    101: "Rahul",
    102: "Anita",
    103: "Kiran",
    104: "Sneha",
    105: "Arjun",
    106: "Pooja",
    107: "Vivek",
    108: "Meena",
    109: "Rohit",
    110: "Aakash"
}        
    
    books = {
    101: {"name": "1984", "author": "george orwell"},
    102: {"name": "harry potter", "author": "j.k. rowling"},
    103: {"name": "the hobbit", "author": "j.r.r. tolkien"},
    104: {"name": "murder on the orient express", "author": "agatha christie"},
    105: {"name": "the da vinci code", "author": "dan brown"},
    106: {"name": "the alchemist", "author": "paulo coelho"},
    107: {"name": "pride and prejudice", "author": "jane austen"},
    108: {"name": "the adventures of tom sawyer", "author": "mark twain"},
    109: {"name": "the old man and the sea", "author": "ernest hemingway"},
    110: {"name": "the great gatsby", "author": "f. scott fitzgerald"},
    111: {"name": "war and peace", "author": "leo tolstoy"},
    112: {"name": "oliver twist", "author": "charles dickens"},
    113: {"name": "sherlock holmes", "author": "arthur conan doyle"},
    114: {"name": "the shining", "author": "stephen king"},
    115: {"name": "to kill a mockingbird", "author": "harper lee"},
    116: {"name": "the kite runner", "author": "khaled hosseini"},
    117: {"name": "five point someone", "author": "chetan bhagat"},
    118: {"name": "the blue umbrella", "author": "ruskin bond"},
    119: {"name": "malgudi days", "author": "r.k. narayan"},
    120: {"name": "hamlet", "author": "william shakespeare"}
}

    book_names = {
    101: {"name": "1984", "quantity": 4},
    102: {"name": "harry potter", "quantity": 3},
    103: {"name": "the hobbit", "quantity": 2},
    104: {"name": "murder on the orient express", "quantity": 4},
    105: {"name": "the da vinci code", "quantity": 3},
    106: {"name": "the alchemist", "quantity": 4},
    107: {"name": "pride and prejudice", "quantity": 2},
    108: {"name": "the adventures of tom sawyer", "quantity": 4},
    109: {"name": "the old man and the sea", "quantity": 3},
    110: {"name": "the great gatsby", "quantity": 4},
    111: {"name": "war and peace", "quantity": 2},
    112: {"name": "oliver twist", "quantity": 3},
    113: {"name": "sherlock holmes", "quantity": 4},
    114: {"name": "the shining", "quantity": 3},
    115: {"name": "to kill a mockingbird", "quantity": 4},
    116: {"name": "the kite runner", "quantity": 3},
    117: {"name": "five point someone", "quantity": 4},
    118: {"name": "the blue umbrella", "quantity": 3},
    119: {"name": "malgudi days", "quantity": 4},
    120: {"name": "hamlet", "quantity": 2}
}

 
    employees = {
    111: {"name": "Arjun", "role": "manager"},
    112: {"name": "Ravi", "role": "supervisor"},
    113: {"name": "Kiran", "role": "supervisor"},
    114: {"name": "Manoj", "role": "supervisor"}
}
    
    issue_books = {
    101: ["1984"],
    103: ["the hobbit"],
    105: ["the da vinci code"],
    108: ["the adventures of tom sawyer"],
    110: ["the great gatsby"]
}

            
    def add_book(self, employee_id):

        if employee_id not in self.employees:
            print("Invalid employee ID")
            return

        print(f"Hello {self.employees[employee_id]['name']}, Welcome to Library Management Portal")
        print("Press '1' to add new book into Library \nPress '2' for exit")

        choice = int(input("Enter your response: "))
        if choice != 1:
            print(f"{self.employees[employee_id]['name']}, Thanks for using")
            return

        book = input("Enter name of book: ")
        author = input("Enter name of author: ")

        
        for bid, info in self.book_names.items():
            if book == info['name']:
                print(f"{book} already exists in the Library")
                quan = int(input("Enter quantity to increase: "))
                info['quantity'] += quan
                print(f"{book} quantity updated successfully")
                return

       
        bid = random.randint(100, 999)
        while bid in self.book_names:
            bid = random.randint(100, 999)

        quan = int(input("Enter quantity: "))
        self.book_names[bid] = {'name': book, 'quantity': quan}
        self.books[bid] = {'name': book, 'author': author}

        print(f"Book added successfully")
        print(f"Book ID: {bid}")

            
                                 
    def issue_book(self, employee_id):

        if employee_id not in self.employees:
            print("Invalid employee ID")
            return

        print(f"Hello {self.employees[employee_id]['name']}, Welcome to Library Management Portal")
        print("Press '1' to issue a book \nPress '2' for exit")

        choice = int(input("Enter your response: "))

        if choice != 1:
            print(f"{self.employees[employee_id]['name']}, Thanks for using")
            return

        student_name = input("Enter name of student: ")
        student_id = int(input("Enter ID of the student: "))

        if student_id not in self.students:
            print(f"{student_id} - {student_name} is not associated with our college")
            return

        book_name = input("Enter the book name: ")

        for bid, info in self.book_names.items():
            if book_name == info['name']:
                if info['quantity'] > 0:
                    info['quantity'] -= 1
                    self.issue_books[student_id] = [bid, info['name']]
                    print(f"{info['name']} is issued to {student_name}")
                    print("Book issued successfully")
                    return
                else:
                    print("Book is currently out of stock")
                    return

        print(f"{book_name} is not available in our library")
                    
                    
    def return_book(self,id):
        print(f"Hello {self.employees[id]['name']} , Welcome to Library Management Portal")              
        print("Press '1' to return a book \nPress '2' for exit ") 
        choose=int(input("Enter your response:"))
        if choose==1:
            id=int(input("Enter ID of the student:"))
            a=self.issue_books[id]
            print(a)        
            if id in self.students:
                bid=int(input("Enter the ID of book:"))
                if bid in self.issue_books:
                    x=self.issue_books[id]
                    print(x)
                    bname=str(input("Enter book name :"))
                    self.book_names[bid]=bname
                    print("Book returned successfull")     
            else:
                print(f"{id} is not associated with our college")                                 
        else:
            print(f"{self.employees[id]['name']} , Thanks for using ")
                                 
    
    def search(self):
        print("Press '1' for search by Book name \nPress '2' for search by Author")
        choice=int(input("Enter your respone:"))
        if choice==1:
            bname=str(input("Enter book name:"))
            for id,key in self.book_names.items():
                if bname==key['name']:
                    print(self.book_names[id])
            else:
                print(f"{bname} is not in the Library ")   
        elif choice==2:
            author=str(input("Enter name of author to search :")) 
            for id,key in self.books.items():
                if author==key['author']:
                    print(self.book_names[id])                
                         
                
    def book_history(self):
        id=int(input("Enter ID of the student:"))
        if id in self.issue_books:
            a=self.issue_books[id]    
            print("Details : ", a)
        else:
            print('You have not took any books ')    
    
    
    def details(self):
        print("Press '1' for seeing books as of now added books \nPress '2' for seeing what books library have ")   
        choose=int(input("Enter your choice:")) 
        if choose==1:
            print(self.books)
        elif choose==2:
            print(self.book_names)
        else:
            print("You have entered ivalid response")        

l=Library()  
def last():
    identity=str(input("Enter your identity :")) 
    if identity=='student':
        id=int(input("Enter your student id :"))
        if id in l.students:
            print(f"Hello {l.students[id]} , Welcome to Library Student Portal") 
            
            print("""Press '1' know the status of a books \nPress '2' for knowing any borrowed books on your id \nPress '3' for how many books and history of books in library \nPress '4' fo exit """)
            
            choice=int(input("Enter your response:"))
            if choice==1:
                l.search()
            elif choice==2:
                l.book_history()    
            elif choice==3:
                l.details()
            else:
                print(f"{l.students[id]} , Thanks for using ")  
            
            print("Press '1' to use portal \nPress '2' for exit")    
            response=int(input("Enter your response:"))
            if response==1:
                last()
            elif response==2:
                print(f"{l.students[id]} , Thanks for using ")        
                     
    elif identity=='employee':
        id=int(input("Enter your employee id :"))
        if id in l.employees:
            print(f"Hello {l.employees[id]['name']} , Welcome to Library Management Portal") 
            print("""Press '1' to add a book \nPress '2' to issue a book \nPress '3' to return a book \nPress '4' know the status of a book \nPress '5' for knowing any borrowed books on student id  \nPress '6' for how many books and history of books in library \nPress '7' fo exit """) 
            choice=int(input("Enter your response:"))
            if choice==1:
                l.add_book(id)
            elif choice==2:
                l.issue_book(id)    
            elif choice==3:
                l.return_book(id)
            elif choice==4:
                l.search()
            elif choice==5:
                l.book_history()    
            elif choice==6:
                l.details()
            elif choice==7:
                print(f"{l.employees[id]['name']} , Thanks for using ")  
            else:
                print("Invalid response")
                
            print("Press '1' to use portal \nPress '2' for exit")    
            response=int(input("Enter your response:"))
            if response==1:
                last()
            elif response==2:
                print(f"{l.students[id]} , Thanks for using ")
                
                
    else:
        print("Sorry , Wrong response")            
        
last()                 
          