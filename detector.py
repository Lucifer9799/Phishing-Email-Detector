import re
print('Welcome to Phishing detector')
with open("emails/phishing emails/phish1.txt", "r") as file:
    email = file.read()
print(email)

score = 0
suspicious_words =["urgent","verify","suspended","suspension"]
for words in suspicious_words: 
 if words in email.lower():
    print ('found:', words)
    score  = score + 1
    
 else:
    print('no suspicious words found')
 
links = re.findall(r'https?://\S+', email)
print(links)
for link in links:
    print("Found URL:", link)
sevrity = 0
suspicious_symbl =['-','@','%']
for symbl in suspicious_symbl:
 if symbl in email.lower():
    print('suspicious symbol', symbl)
    sevrity = sevrity + 1
    
 else:
    print('clean email')

import re
print('Welcome to Phishing detector')
with open("emails/phishing emails/phish1.txt", "r") as file:
    email = file.read()
print(email)

score = 0
suspicious_words =["urgent","verify","suspended","suspension"]
for words in suspicious_words: 
 if words in email.lower():
    print ('found:', words)
    score  = score + 1
    
 else:
    print('no suspicious words found')
 
links = re.findall(r'https?://\S+', email)
print(links)
for link in links:
    print("Found URL:", link)
sevrity = 0
suspicious_symbl =['-','@','%']
for symbl in suspicious_symbl:
 if symbl in email.lower():
    print('suspicious symbol', symbl)
    sevrity = sevrity + 1
    
 else:
    print('clean email')

risk = int(sevrity) + int(score)
 if risk > 4:
   print('Risk High')
 elif risk > 3:
   print('Medium risk')
 else:
  print('low risk')


  
