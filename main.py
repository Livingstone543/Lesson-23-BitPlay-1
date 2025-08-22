def iseveodd(n) :
 if(n ^ 1 == n + 1) :
  return True; 
 else :
    return False
    
number =int(input("Enter a number:"))

if iseveodd(number) :
 print("Even")
else :
 print("Odd")