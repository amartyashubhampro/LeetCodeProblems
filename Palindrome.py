x = input("Enter a number: ") # Taking input from user

if x == x[::-1]:
  # Checks if the number is a palindrome or not by evaluting whether the number is same from frontwards and backwards
  print("True")
else:
  print("False")

