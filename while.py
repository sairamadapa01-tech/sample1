#condies = 10
#while condies>0:
  #print("condies are there ")
 # condies-=1





n = int(input("Enter a number: "))
smallest = 9

while n > 0:
    digit = n % 10
    if digit < smallest:
        smallest = digit
    n = n // 10

print("Smallest digit is:", smallest)
