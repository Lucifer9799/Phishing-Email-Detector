

import re
print('Welcome to Phishing detector')
email = input("whats the suspicious email:" ,)
def read_email(path):
 with open(path, "r") as file:
  email = file.read()

 return email

def detect_words(email):
 suspicious_words =["urgent","verify","suspended","suspension"]
 score = 0
 print("something found")
 for words in suspicious_words: 
  if words in email.lower():
    print ('found:', words)
    score  = score + 1
    
  else:
    print('no suspicious words found')
    score = 0
def extract_urls(email):
 score = 0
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

extract_urls(email)
read_email(email)
  
