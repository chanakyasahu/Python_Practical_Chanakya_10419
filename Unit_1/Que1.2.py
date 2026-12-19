# Unit: 1
# Question: 1.2 - Text Forensics & Password Policy Auditor

paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = paragraph.split()
sentences = [s for s in paragraph.replace("!", ".").replace("?", ".").split(".") if s.strip()]

upper = lower = digits = special = spaces = 0
for ch in paragraph:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("\n===== TEXT REPORT =====")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

palindrome_words = []
reversed_words = []
for word in words:
    clean = word.strip(".,!?;:").lower()
    if len(clean) > 1 and clean == clean[::-1]:
        palindrome_words.append(word)
    reversed_words.append(word[::-1])

print("Palindrome words:", palindrome_words)
print("Reversed words:", reversed_words)

print("\nMasked preview:")
masked = paragraph
if "@" in masked:
    email_parts = masked.split()
    for item in email_parts:
        if "@" in item and "." in item:
            name, domain = item.split("@", 1)
            if len(name) > 1:
                masked = masked.replace(item, name[0] + "***@" + domain)
print(masked)

rules = [
    len(password) >= 10,
    any(ch.islower() for ch in password) and any(ch.isupper() for ch in password),
    any(ch.isdigit() for ch in password),
    any(not ch.isalnum() and not ch.isspace() for ch in password),
    " " not in password
]
print("\n===== PASSWORD REPORT =====")
rule_names = ["Length at least 10", "Uppercase and lowercase", "Contains a digit",
              "Contains a symbol", "No spaces"]
for name, passed in zip(rule_names, rules):
    print(name + ":", "Passed" if passed else "Failed")
score = sum(rules)
print("Password strength:", score, "/ 5")