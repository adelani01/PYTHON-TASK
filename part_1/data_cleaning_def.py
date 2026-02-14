


def clean_scores(digits):
    cleaned_list = []
    for digit in digits:
        if digit is not None and digit  != "":
            try:
                number = float(digit)  # added conversion to float with possibility of floating number in the scores
                if number.is_integer():
                 cleaned_list.append(int(number))
                else:
                    cleaned_list.append(number)
            except ValueError:
                pass  

    return cleaned_list

