full_bar = "#"
empty_bar = " "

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
    return points        

print(password("1234567hello"))
print(password("123456Hello"))