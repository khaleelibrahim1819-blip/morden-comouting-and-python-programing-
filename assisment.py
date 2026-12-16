
users = [
    {"card": "1001", "name": "Ali", "pin": "1234", "choice": 1, "answer": "Ayesha"},
    {"card": "1002", "name": "Rahul", "pin": "2345", "choice": 2, "answer": "Amit"},
    {"card": "1003", "name": "John", "pin": "3456", "choice": 3, "answer": "Johnny"},
    {"card": "1004", "name": "Sam", "pin": "4567", "choice": 4, "answer": "Tommy"}
]

questions = [
    "What is your mother's maiden name?",
    "What was your childhood best friend's name?",
    "What was your childhood nickname?",
    "What was your first pet?"
]

card = input("Enter your card number: ")
pin = input("Enter your PIN number: ")

found = False

for user in users:
    if user["card"] == card:
        found = True

        if user["pin"] == pin:
            print("Security Question:")
            print(questions[user["choice"] - 1])

            ans = input("Enter your security answer: ")

            if ans.lower() == user["answer"].lower():
                users.remove(user)
                print("Record deleted successfully!")
            else:
                print("Wrong security answer!")
        else:
            print("Invalid PIN!")

        break

if found == False:
    print("Card number not found!")

print("Remaining Users:")
print(users)

