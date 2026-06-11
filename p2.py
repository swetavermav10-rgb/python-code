a=121
if str(a)==str(a)[::-1]:
     print(a,"It's Palindrome")
else:
     print(a,"It's not Palindrome")








positive_bucket = []
negative_bucket = []
zero_bucket = []

for num in range(-25, 26):
    if num > 0:
        positive_bucket.append(num)
    elif num < 0:
        negative_bucket.append(num)
    else:
        zero_bucket.append(num)

print("Positive Bucket:", positive_bucket)
print("Negative Bucket:", negative_bucket)
print("Zero Bucket:", zero_bucket)
