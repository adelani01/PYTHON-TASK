# Frequency analysis for words with results as a dictionary and sorting in highest frequency


# counting Frequency
Frequency = {}
words = ["ai", "ml", "ai", "python","ml", "ai"]

for word in words:
    if word in Frequency:
        Frequency[word] += 1
    else:
        Frequency[word] = 1

# Sorting Frequency in descending order
sorted_Frequency = dict(sorted(Frequency.items(), key=lambda word:word[1] , reverse =True))

#Expected output
print(sorted_Frequency)