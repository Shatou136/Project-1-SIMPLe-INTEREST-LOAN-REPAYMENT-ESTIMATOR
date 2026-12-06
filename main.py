import json
import math

# ==========================================
# SIMPLE INTEREST AND LOAN ESTIMATOR
# Student: ISATU MOHAMADU
# ==========================================


# SECTION 1: SIMPLE INTEREST FUNCTION

def calculate_simple_interest(principal, annual_rate, loan_months):

    time = loan_months / 12

    interest = (principal * annual_rate * time) / 100

    return interest


# SECTION 2: COMPOUND INTEREST FUNCTION

def calculate_compound_interest(principal, annual_rate, loan_months):

    time = loan_months / 12

    final_amount = principal * (1 + annual_rate / 100) ** time

    interest = final_amount - principal

    return interest


# SECTION 3: INPUT VALIDATION FUNCTIONS


# Validate loan amount

def get_positive_float(prompt):

    while True:

        try:
            value = float(input(prompt))

            if not math.isfinite(value) or value <= 0:
                print("Error: Amount must be a valid number greater than zero.")

            else:
                return value

        except ValueError:
            print("Error: Please enter a valid number.")

# Validate interest rate

def get_non_negative_float(prompt):

    while True:

        try:
            value = float(input(prompt))

            if not math.isfinite(value) or value < 0:
                print("Error: Please enter a valid non-negative interest rate.")

            else:
                return value

        except ValueError:
            print("Error: Please enter a valid interest rate.")

# Validate loan duration
def get_positive_integer(prompt):

    while True:

        try:
            value = int(input(prompt))

            if value <= 0:
                print("Error: Loan duration must be greater than zero.")

            else:
                return value

        except ValueError:
            print("Error: Please enter a whole number of months.")


# Validate interest method selection
def get_interest_choice():

    while True:

        print("\nChoose your interest calculation method:")
        print("1. Simple Interest")
        print("2. Compound Interest")

        choice = input("Enter your choice (1 or 2): ")

        if choice == "1" or choice == "2":
            return choice

        else:
            print("Error: Please select either 1 or 2.")



# SECTION 4: SAVE LOAN RECORDS

def save_loan_record(record):
    # Try to open the existing records file
    try:
        with open("loan_records.json", "r") as file:
            records = json.load(file)

    # If the file does not exist, start with an empty list
    except FileNotFoundError:
        records = []

    # Add the new loan record to the list
    records.append(record)

    # Save all records back into the JSON file
    with open("loan_records.json", "w") as file:
        json.dump(records, file, indent=4)

    print("\nLoan record saved successfully!")



# SECTION 5: DISPLAY SAVED LOAN RECORDS

def display_loan_records():

    # Open the JSON file and read its contents
    try:
        with open("loan_records.json", "r") as file:
            records = json.load(file)

    except FileNotFoundError:
        print("\nNo loan records found.")
        return

    # Check whether the file contains any records
    if not records:
        print("\nThere are no saved loan records.")
        return

    print("\n==========================================")
    print("             SAVED LOAN RECORDS")
    print("==========================================")

    # Go through each saved loan record
    for number, record in enumerate(records, start=1):

        print(f"\nLoan Record #{number}")
        print("------------------------------------------")

        print(f"Principal: {record['principal']:,.2f} FCFA")
        print(f"Interest Rate: {record['annual_rate']:.2f}%")
        print(f"Duration: {record['loan_months']} months")
        print(f"Interest Method: {record['interest_method']}")
        print(f"Interest Payable: {record['interest']:,.2f} FCFA")
        print(f"Total Repayment: {record['total_repayment']:,.2f} FCFA")
        print(f"Monthly Installment: {record['monthly_installment']:,.2f} FCFA")

    print("\n==========================================")



# SECTION 6: MAIN PROGRAM

print("==========================================")
print("       SIMPLE INTEREST AND LOAN ESTIMATOR")
print("==========================================")

print("Welcome to my loan estimator!")
print("Student: ISATU MOHAMADU")


# Collect validated loan information

principal = get_positive_float(
    "\nEnter the loan amount (FCFA): "
)

annual_rate = get_non_negative_float(
    "Enter the annual interest rate (%): "
)

loan_months = get_positive_integer(
    "Enter the loan duration (months): "
)


# Ask user to select interest method

choice = get_interest_choice()


# Perform the selected calculation

if choice == "1":

    interest = calculate_simple_interest(
        principal, annual_rate, loan_months
    )

    method = "Simple Interest"

else:

    interest = calculate_compound_interest(
        principal, annual_rate, loan_months
  )

    method = "Compound Interest"


# Calculate repayment information

total_repayment = principal + interest

monthly_installment = total_repayment / loan_months

# Create a dictionary containing the loan information
loan_record = {
    "principal": principal,
    "annual_rate": annual_rate,
    "loan_months": loan_months,
    "interest_method": method,
    "interest": interest,
    "total_repayment": total_repayment,
    "monthly_installment": monthly_installment
}

# Save the loan information
save_loan_record(loan_record)

# Display all previously saved loan records
display_loan_records()

# Display loan summary

print("\n==========================================")
print("              LOAN SUMMARY")
print("==========================================")

print(f"Interest Method: {method}")

print(f"Principal: {principal:,.2f} FCFA")

print(f"Annual Interest Rate: {annual_rate:.2f}%")

print(f"Loan Duration: {loan_months} months")

print(f"Interest Payable: {interest:,.2f} FCFA")

print(f"Total Repayment: {total_repayment:,.2f} FCFA")

print(f"Monthly Installment: {monthly_installment:,.2f} FCFA")

print("==========================================")
print("Thank you for using my loan estimator!")
