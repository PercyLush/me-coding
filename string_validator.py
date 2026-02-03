
def no_special_characters(String: str) -> bool:
    """
    Checks if String contains only of numbers and letters\n
    Returns True/False
    """
    # Let us assume we are validating whether the email is valid email
    email = String.split("@", 1)
    if len(email) != 2:
        print(f"{String} [Not Valid Email]")
        return False
    
    email_name = email[0]
    email_domain = email[1]

     # Only allow ASCII letters + digits
    if not (email_name.isascii() and email_name.isalnum()):
        print(f"{String} [Special Characters Detected]")
        return False
    
    if email_domain != "gradesmatch.com":
        print(f"{String} [Not Gradesmatch Email]")
        return False    
    return True

my_mail = "pércybheki3@gradesmatch.com"
print(no_special_characters(my_mail))