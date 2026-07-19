
logo = """           
 ,adPPYba, ,adPPYYba,  ,adPPYba, ,adPPYba, ,adPPYYba, 8b,dPPYba,  
a8"     "" ""     `Y8 a8P_____88 I8[    "" ""     `Y8 88P'   "Y8  
8b         ,adPPPPP88 8PP"""""""  `"Y8ba,  ,adPPPPP88 88          
"8a,   ,aa 88,    ,88 "8b,   ,aa aa    ]8I 88,    ,88 88          
 `"Ybbd8"' `"8bbdP"Y8  `"Ybbd8"' `"YbbdP"' `"8bbdP"Y8 88   
            88             88                                 
           ""             88                                 
                          88                                 
 ,adPPYba, 88 8b,dPPYba,  88,dPPYba,   ,adPPYba, 8b,dPPYba,  
a8"     "" 88 88P'    "8a 88P'    "8a a8P_____88 88P'   "Y8  
8b         88 88       d8 88       88 8PP""""""" 88          
"8a,   ,aa 88 88b,   ,a8" 88       88 "8b,   ,aa 88          
 `"Ybbd8"' 88 88`YbbdP"'  88       88  `"Ybbd8"' 88          
              88                                             
              88           
"""
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
print(logo)

def caesar():
    print("Type 'encode' to encrypt, type 'decode' to decrypt.")
    method = input("Type your choice: ")
    msg = input("Type your message: ")
    msg = msg.lower()
    shift = int(input("Type the shift number: "))

    def encode():
        result = ""
        for i in msg:
            if i in alphabet:
                result += alphabet[(alphabet.index(i) + shift) % len(alphabet)]
            else:
                result += i
        print(f"Here the encoded result: {result}")

    def decode():
        result = ""
        for i in msg:
            if i in alphabet:
                result += alphabet[(alphabet.index(i) - shift) % len(alphabet)]
            else:
                result += i
        print(f"Here the decoded result: {result}")


    if method == "encode":
        encode()
    elif method == "decode":
        decode()
    else:
        print("Please enter correct choice!")

    again = input("Type 'yes' if you want to go again. Otherwise type 'no': ")
    again = again.lower()
    if again == "yes":
        caesar()
    elif again == "no":
        print("Goodbye!")
        quit()
    else:
        print("Please enter correct choice!")

caesar()
