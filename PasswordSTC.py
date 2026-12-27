full_bar = "#"
empty_bar = " "

def password(pwd):
    points = 0
    if len(pwd) >= 8:
        points = points + 1
        

print(password("1234567hello"))