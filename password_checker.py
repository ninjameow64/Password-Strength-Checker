full_bar = "🟩"
empty_bar = "⬜"
special_char = ["!","@",'#','$','%','^','&',"*"]

def password(pwd):
    points = 0
    if len(pwd) >= 8:
        points = points + 1
    if any(char.islower() for char in pwd):
        points = points + 1
    if any(char.isupper() for char in pwd):
        points = points + 1
    if any(char.isdigit() for char in pwd):
        points = points + 1
    if any(sc in pwd for sc in special_char):
        points = points + 1
    if len(pwd) == 0:
        status = "Empty"
    elif points <= 2:
        status = "Weak"
    elif points < 5:
        status = 'Good!'
    else:
         status = 'Secure!'
    bar = f'{status}|Points:{points}\n[{full_bar*points}{empty_bar*(5-points)}]'
    return bar
        
def main():
    print("|Password strength checker|\n|Exit the program by typing 'quit'|")
    while True:
        pwd_input = input('\nEnter a password to check: ').strip()
        if pwd_input == 'quit':
            break
        print((password(pwd_input)))

if __name__ == "__main__":
    main()
