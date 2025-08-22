import os
import time

#function to clear the terminal
def clear_terminal():
    os.system("cls" if os.name=='nt' else 'clear')

class Member:
    def __init__(self,first_name,last_name,membership_id,membership_status='inactive'):
        self.first_name=first_name
        self.last_name=last_name
        self.membership_id=membership_id
        self.membership_status=membership_status

    def display_member(self):
        print(f"\nFirst Name: {self.first_name}")
        print(f"Last Name: {self.last_name}")
        print(f"Membership ID: {self.membership_id}")
        print(f"Membership status: {self.membership_status}")
        print("_"*20)

#This function creats new members
def create_member():
    first_name=input("Enter first name: ")    
    last_name=input("Enter last name: ")    
    membership_id=input("Enter membership id: ")    
    membership_status=input("Enter membership status: ")
    
    if not membership_status:
        membership_status="inactive"
    return Member(first_name,last_name,membership_id,membership_status)

#This function seaches for members
def search_member(members):
    clear_terminal()
    found_members=[]
    print("\nSearch by:\n")
    print("1. Membership ID")
    print("2. First Name")
    print("3. Membership Status")
    print("4. Last Name\n")
    choice=input("Enter your choice: ")
    if choice=='1':
        membership_id=input("Enter the membership ID to search: ")
        for x in members:
            if x.membership_id.lower()==membership_id.lower():
                found_members.append(x)
                break
    elif choice=='2':
        first_name=input("Enter the first name to search: ")
        for x in members:
            if x.first_name.lower()==first_name.lower():
                found_members.append(x)
    elif choice=='3':
        status=input("Enter the membership status to search (active / inactive): ")
        for x in members:
            if x.membership_status.lower()==status.lower():
                found_members.append(x)
    elif choice=='4':
        last_name=input("Enter the last name to search: ")
        for x in members:
            if x.last_name.lower()==last_name.lower():
                found_members.append(x)
    else:
        print("\nInvalid choice.")
        time.sleep(2)
    if found_members:
        clear_terminal()
        print("\nMembers found:\n")
        for i in found_members:
            i.display_member()
    else:
        print("\nMember not found")
    time.sleep(4)
    

members=[]
#This the main loop
while True:
    clear_terminal()
    print("\n\nWelcome to Gym Membership Management")
    print("\n\nChoose an Action:\n")
    print("1. Add new member")
    print("2. Display all members")
    print("3. Search for a member")
    print("4. Exit\n")

    choice=input("Enter your choise: ")

    if choice=='1':
        clear_terminal()
        members.append(create_member())
        print("Member added successfully!")
        time.sleep(2)
    elif choice=='2':
        if not members:
            print("The list is empty.")
            time.sleep(2)
        else:
            clear_terminal()
            print("Members:\n")
            for x in members:
                x.display_member()
            time.sleep(4)
    elif choice=='3':
        if members:
            search_member(members)
        else:
            print("No one in the list.")
            time.sleep(2)
    elif choice=='4':
        print("Exiting......")
        break
    else:
        print("Invalid choice.Try again.")
        time.sleep(2)
