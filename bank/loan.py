def loan_calculator(principal, rate, time):
    """
    Calculate the simple interest for a loan.

    :param principal: The principal amount of the loan.
    :param rate: The annual interest rate (in percentage).
    :param time: The time period of the loan (in years).
    :return: The simple interest calculated.
    """
    interest = (principal * rate * time) / 100
    return interest

def loan_summary(principal, rate, time):
    """
    Provide a summary of the loan including principal, interest, and total amount.

    :param principal: The principal amount of the loan.
    :param rate: The annual interest rate (in percentage).
    :param time: The time period of the loan (in years).
    :return: A dictionary containing the principal, interest, and total amount.
    """
    interest = loan_calculator(principal, rate, time)
    total_amount = principal + interest
    return {
        "Principal": principal,
        "Interest": interest,
        "Total Amount": total_amount
    }

def loan_eligibility_check(credit_score, income):
    """
    Check if a person is eligible for a loan based on credit score and income.

    :param credit_score: The credit score of the applicant.
    :param income: The annual income of the applicant.
    :return: True if eligible, False otherwise.
    """
    if credit_score >= 700 and income >= 30000:
        return True
    else:
        return False