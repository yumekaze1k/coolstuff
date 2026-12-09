def caesar_cipher(text, shift):
    result =[]
    for char in text:
        if char.isalpha():
            shift_base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - shift_base + shift) % 26 + shift_base))
        else:
            result.append(char)
    return "".join(result)

while True:
    mode=input("type 'encrypt' or 'decrypt' or 'exit' which one you want: ").strip().lower()
    if mode == 'exit':
        print("bye have a great time")
        break
    if mode not in ['encrypt', 'decrypt']:
        print("that aint a mode buddy boy type in 'encrypt' or 'decrypt' or you will get deported to israel.")
    else:

        text = input("enter your text big boy: ")
        while True: 
            try:
                shift = int(input("Enter shift value: "))
                break
            except ValueError:
                print("not quite my tempo enter valid shift values or sachin will come touch you")
        
        if mode== 'decrypt':
                    shift = -shift
            
        output = caesar_cipher(text, shift)
        label = "Encrypted" if mode == 'encrypt' else "Decrypted"
        print(f"{label} text: {output}")
            
