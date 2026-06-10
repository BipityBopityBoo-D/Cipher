'''
This program encodes a given message with a Ceaser
cipher and returns the encoded message.
'''


# Create function
def caesar_cipher(text):
    '''
    This function takes a a string and encodes it with a 15 character
    shift using a Ceaser cipher. It converts the characters to ASCII
    and then shifts them individually, adding them to the result.
    '''
    shift = 15
    result = ""
    for char in text:
        if char.isalpha():
            # Sorts between lower and upper case
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result


# Example usage:
message = input("Please enter the message you would like to encode: ")
encrypted = caesar_cipher(message)
print(f"Encrypted: {encrypted}")
