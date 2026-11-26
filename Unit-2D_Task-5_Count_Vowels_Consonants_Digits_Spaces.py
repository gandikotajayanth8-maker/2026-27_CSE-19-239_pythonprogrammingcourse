s = input("Enter a String:")
vowels=0
consonents=0
digits=0
spaces=0
for ch in s:
    if ch.lower() in "aeiou":
        vowels=vowels+1
    elif ch.isalpha():
        consonents=consonents+1    
    elif ch.isdigit():
        digits=digits+1
    else:
        spaces=spaces+1
print(f"vowels:{vowels}")
print(f"consonents:{consonents}")
print(f"digis:{digits}")
print(f"spaces:{spaces}")

