
# What I wrote is very complicated (not good ): ), but it works. 
# First, I check whether each one is a case letter or symbol. 
# Then conduct a classification discussion. So it looks very troublesome. 
# In addition, I update their comparison through a while loop to obtain their index at alphabet, 
# and then increase or decrease this index to retrieve new encrypted or revealed values from alphabet.
#Finally, place them in the list that needs to be returned and return.


def caesar_encrypt(key, message):
    """Encrypt a message"""
    alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    alphabet_lowercase = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']


    encrypted_message = ""
    new_key = key % 26

    for letters in message:
        
        if letters in "!@#$%^&*().,:;""":
            encrypted_message += letters
        elif letters == " ":
            encrypted_message += letters
        else:
            if letters in alphabet:
                i = 0
                while i < 26:
                    if new_key + i <= 25:
                        if alphabet[i] == letters:
                            encrypted_message += alphabet[i+new_key]
                        i += 1
                    else:
                        if alphabet[i] == letters:
                            encrypted_message += alphabet[i + new_key - 26]
                        i += 1
            elif letters in alphabet_lowercase:
                i = 0
                while i < 26:
                    if new_key + i <= 25:
                        if alphabet_lowercase[i] == letters:
                            encrypted_message += alphabet_lowercase[i+new_key]
                        i += 1
                    else:
                        if alphabet_lowercase[i] == letters:
                            encrypted_message += alphabet_lowercase[i + new_key - 26]
                        i += 1
                               
    return encrypted_message





def caesar_decrypt(key, message):
    """Decrypt a message"""
    alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    alphabet_lowercase = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

    decrypted_message = ""
    new_key = key % 26

   
    for letters in message:
        
        if letters in "!@#$%^&*().,:;":
            decrypted_message += letters
        elif letters == " ":
            decrypted_message += letters
            
        else:
            if letters in alphabet:
                i = 0
                while i < 26:
                    if i - new_key >= 0:
                        if alphabet[i] == letters:
                            decrypted_message += alphabet[i - new_key]
                        i += 1
                    else:
                        if alphabet[i] == letters:
                            decrypted_message += alphabet[i-new_key+26]
                        i += 1
            elif letters in alphabet_lowercase:
                i = 0
                while i < 26:
                    if i - new_key >= 0:
                        if alphabet_lowercase[i] == letters:
                            decrypted_message += alphabet_lowercase[i - new_key]
                        i += 1
                    else:
                        if alphabet_lowercase[i] == letters:
                            decrypted_message += alphabet_lowercase[i-new_key+26]
                        i += 1
    
    
    return decrypted_message

#test
print(caesar_decrypt(12, "Experience is the teacher of all things."))
print(caesar_encrypt(12, "Sldsfwsbqs wg hvs hsoqvsf ct ozz hvwbug."))