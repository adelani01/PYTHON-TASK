"""Data cleaning for a given list of raw student scores to return the following:
Cleaned list, average score, higehest and lowest score"""



# Raw student scores:
scores = ["85", "90", None, "78", "90", "abc", "100", "", "67"]



cleaned_list = []

for score in scores:
    if score is not None and score  != "":
        try:
            number = float(score)  # added conversion to float with possibility of floating number in the scores
            if number.is_integer():
                cleaned_list.append(int(number))
            else:
                cleaned_list.append(number)
        except ValueError:
            pass  



average_score = sum(cleaned_list) / len(cleaned_list)
Highest_score = max(cleaned_list)
Lowest_score = min(cleaned_list)



        

if __name__ == "__main__":
    print(f"Cleaned Scores: {cleaned_list}")
    print(f"AVerage Scores: {average_score}")
    print(f"Highest Score: {Highest_score}")
    print(f"Lowest Score: {Lowest_score}")

    
        


