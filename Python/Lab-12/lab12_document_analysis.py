sentence=input("Enter a sentence: ")

vowels=0
consonants=0
digits=0
spaces=0
special_char=0

vowels=0

words=len(sentence.split())

for ch in sentence:
    if ch in "aeiouAEIOU":
        vowels+=1
    elif ch.isalpha():
        consonants+=1
    elif ch.isdigit():
        digits+=1
    elif ch.isspace():
        spaces+=1
    else:
        special_char+=1

total_char=len(sentence)
total_letters= vowels + consonants

if total_letters>0:
    vowel_percent=(vowels/total_letters)*100
else:
    vowel_percent=0

print("=========================================")
print("         DOCUMENT ANALYSIS REPORT        ")
print("=========================================")

print(f"Sentence: {sentence}")
print(f"Total characters: {total_char}")

print("\n--- Character Breakdown ---")
print(f"Words: {words}")
print(f"Vowels: {vowels}")
print(f"Consonants: {consonants}")
print(f"Digits: {digits}")
print(f"Spaces: {spaces}")
print(f"Special characters: {special_char}")

print("\n--- Summary ---")
print(f"Total letters: {total_letters}")
print(f"Vowel percentage: {vowel_percent:.1f}%")

print("===========================================")
print("Analysis complete!")
print("===========================================")