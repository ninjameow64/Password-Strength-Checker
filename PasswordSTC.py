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
    status = ""
    if points == 0:
        return "Empty"
    elif points <= 2:
        status += "Weak"
    elif points < 5:
        status += 'Good!'
    else:
         status += 'Secure!'
    bar = f'    {status}\n [{full_bar*points}{empty_bar*(5-points)}]'
    return bar
        
               

print(password("1234567hello"))
print(password("123456Hello"))
print(password("123456Hello!"))
print(password("1234h"))