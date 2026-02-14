from pathlib import Path

path = Path('text_files/data.txt')
digits = path.read_text().splitlines()



cleaned_list = []
for digit in digits:
    if digit is not None and digit  != "":
    # if isinstance(digit, str) and digit != "":
        try:
            number = float(digit)  # added conversion to float with possibility of floating number in the scores
            if number.is_integer():
                cleaned_list.append(int(number))
            else:
                cleaned_list.append(number)
        except (ValueError ,TypeError):
               print(f"Invalid data found in file: {digit}")

