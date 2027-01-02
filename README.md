# Password Strength Checker  
   
A small Python program that checks how strong a password is. It tests the password against some common password rules, gives one point for each rule it passes, and shows a strength bar with a message: **Weak**, **Good**, or **Secure**.  
   
This is a practice project I made while learning Python and to get hands on practice with git. It may not be updated in the future.  
   
## Features  
   
- Checks the password against standard password rules  
- Gives +1 point for each rule that the password passes  
- Shows a bar that fills up according to the password's strength  
- Displays one of three messages: **Weak**, **Good!**, or **Secure!**  
   
## Password Rules  
   
Each rule below gives 1 point if the password meets it:  
   
1. The password has at least 8 characters.  
2. The password contains at least one uppercase letter (A-Z).  
3. The password contains at least one lowercase letter (a-z).  
4. The password contains at least one number (0-9).  
5. The password contains at least one special character (such as `!`, `@`, `#`, or `$`).  
   
## Strength Levels  
   
| Points | Strength Message |  
| ------ | ---------------- |  
| 0 - 2  | Weak             |  
| 3 - 4  | Good!             |  
| 5      | Secure!           |  
   
## Requirements  
   
- Python 3.x  
   
No extra libraries are needed.  
   
## How to Run  
   
1. Clone or download this repository.  
2. Open the python file in an text editor, then enter your password in the function.  
3. Run the program by running it in IDE or in the terminal:
```bash  
python password_checker.py  
```  
   
4. Type a password when the program asks for one.  
5. The program will show the the strength bar along with points. 
   
## Example  
   
```  
|Password strength checker|
|Exit the program by typing 'quit'|

Enter a password to check: [User input]
```  
   
## Notes  
   
This project is only for learning. A password that passes these checks is not guaranteed to be safe, so please don't rely on it for protecting real accounts. Good password managers and longer passphrases are a better choice for real security.  
   
## Feedback  
   
Suggestions and improvements are welcome, though I can't promise I'll be able to make many updates.  
