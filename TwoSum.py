nums = list(map(int,input("ENTER NUMBERS WITH SPACES: "). split()))
target = int(input("ENTER THE TARGET NUMBER : "))

found = False
for i in range(len(nums)):
  for j in range(i+1 , len(nums)):
    if nums[i] + nums[j] == target:
      print("Indices: ", i , j)
      found = True
      break
    if found:
      break

if not found:
  print("NO TWO NUMBERS ADD UP TO THE TARGET.")
