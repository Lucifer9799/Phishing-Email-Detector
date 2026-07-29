import re

def detect_words(text):
    suspicious_words = ["urgent", "verify", "suspended", "suspension"]
    score = 0
    found_words = []
    
    for word in suspicious_words: 
        count = text.lower().count(word)

if count > 0:
    print(f"Found: {word} ({count} occurrences)")

    score += 1 + (count - 1) * 0.5
    
        if count > 0:
            found_words.append(word)

            print(f"Found: {word} ({count} occurrence(s))")

            keyword_score = min(1 + (count - 1) * 0.5, 3)

            score += keyword_score

    if found_words:
        print(f"Suspicious words found: {', '.join(found_words)}")
    else:
        print("No suspicious words found.")
        
    return score

def extract_urls(text):
    links = re.findall(r'https?://\S+', text)
    if links:
        print("Found URLs:", links)
    else:
        print("No Suspicious URLs found.")
    
    # Return 1 point per URL found (or adjust scoring as needed)
    return len(links)

def check_symbols(text):
    # Reduced overly broad symbols like '-'
    suspicious_symbols = ['%']
    severity = 0
    
    for symbol in suspicious_symbols:
        if symbol in text:
            print(f"Suspicious symbol found: '{symbol}'")
            severity += 1
            
    return severity


# --- MAIN EXECUTION ---
print('Welcome to Phishing Detector')
email = input("Enter the suspicious email text: ")

# 1. Run detectors and gather scores
word_score = detect_words(email)
url_score = extract_urls(email)
symbol_score = check_symbols(email)

# 2. Calculate total risk
total_risk = word_score + url_score + symbol_score

print(f"\nTotal Risk Score: {total_risk}")

# 3. Output overall assessment
if total_risk >= 4:
    print('Risk Level: High')
elif total_risk >= 2:
    print('Risk Level: Medium')
elif total_risk >= 1:
    print('Risk Level: Low')
else:
    print("No risk ")