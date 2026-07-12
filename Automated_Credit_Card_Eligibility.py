# Automated Credit Card Eligibility Checker

# Take input from customer
def customer_details():
    print("Enter Customer Details")
    print("-" * 30)

    name = input("Enter Full Name : ")
    age = int(input("Enter Age : "))
    employment = input("Employment Status (Employed/Unemployed) : ")
    income = int(input("Monthly Income : "))
    cibil = int(input("CIBIL Score : "))
    loan = input("Any Active Loan (Yes/No) : ")

    # Print customer details
    print("\n" + "=" * 45)
    print("      CREDIT CARD ELIGIBILITY REPORT")
    print("=" * 45)

    print(f"Name : {name}")
    print(f"Age : {age}")
    print(f"Employment : {employment}")
    print(f"Monthly income : {income}")
    print(f"Cibil score : {cibil}")
    print(f"Active loan : {loan}")

    print("-" * 45)

    # Age Check
    if age < 18 or age > 65:
        print("STATUS : REJECTED")
        print("Reason : Age is not eligible.")
        return

    # Employment Check
    if employment.lower() == "unemployed":
        print("STATUS : REJECTED")
        print("Reason : Applicant is unemployed.")
        return

    # CIBIL Check
    if cibil < 650:
        print("STATUS : REJECTED")
        print("Reason : Low CIBIL Score.")
        return

    # Loan Check
    if loan.lower() == "yes":
        print("STATUS : REJECTED")
        print("Reason : Active loan found.")
        return

    # Card  check
    if income >= 75000 and cibil >= 750:
        print("STATUS : APPROVED")
        print("Card Type : Platinum Card")
        print("Credit Limit : ₹2,50,000")

    elif income >= 50000 and cibil >= 700:
        print("STATUS : APPROVED")
        print("Card Type : Gold Card")
        print("Credit Limit : ₹1,00,000")

    elif income >= 30000:
        print("STATUS : APPROVED")
        print("Card Type : Silver Card")
        print("Credit Limit : ₹50,000")

    else:
        print("STATUS : REJECTED")
        print("Reason : Monthly income is too low.")

    print("=" * 45)
    print("Thank You")
    print("=" * 45)


customer_details()