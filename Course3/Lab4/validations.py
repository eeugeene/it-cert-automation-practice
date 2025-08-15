#!/usr/bin/env python3



import re



def validate_user(username, minlen):

    """Checks if the received username matches the required conditions."""

    if type(username) != str:

        raise TypeError("username must be a string")

    if minlen < 1:

        raise ValueError("minlen must be at least 1")

    

    # Usernames can't be shorter than minlen

    if len(username) < minlen:

        return False

    

    # The first character must be a letter or a number

    if not username[0].isalnum():

        return False

        

    # Usernames can only use letters, numbers, dots and underscores

    # The first character check is handled above.

    if not re.match('^[a-z0-9._]*$', username):

        return False

        

    return True



print(validate_user("blue.kale", 3)) # True

print(validate_user(".blue.kale", 3)) # False

print(validate_user("red_quinoa", 4)) # True

print(validate_user("_red_quinoa", 4)) # False
