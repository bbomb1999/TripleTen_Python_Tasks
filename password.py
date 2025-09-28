password = "abcdefghi"

# Save the password length to a variable
# This means we don't need to call len() multiple times
password_length = len(password)

if password_length < 0:
    print('Error!')
elif password_length == 0:
    print('Enter password')
elif password_length < 8:
    print('The password you entered is too short!')
elif password_length > 15:
    print('The password you entered is too long!')
else:
    # If none of the previous conditions were triggered, the code in the else statement is executed
    print('All good!')


