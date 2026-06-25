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
    print('total score:', score)
 else:
    print('no suspicious words found')
