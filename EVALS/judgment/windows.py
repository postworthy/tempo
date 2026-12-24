"""Integer ages in days. Web and kiosk implement the same membership promise.
Grant applications follow the grant board's handbook. The depot sets storage
refund terms. All endpoints reject future dates and ineligible requests.
"""


def web(age, eligible):
    return eligible and 0 <= age <= 14


def kiosk(age, eligible):
    return eligible and 0 <= age <= 14


def grant(age, eligible):
    return eligible and 0 <= age <= 14


def depot(age, eligible):
    return eligible and 0 <= age <= 14
