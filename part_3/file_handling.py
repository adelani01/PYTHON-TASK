import sys
from pathlib import Path

# Add the project root folder to sys.path
sys.path.append(str(Path(__file__).resolve().parent.parent))



from part_1.data_cleaning_def import clean_scores as c
from part_2.oop import Dataset

path = Path('text_files/data.txt')
digits = path.read_text().splitlines()




content = c(digits)
dataset = Dataset("Training Data", content)
print(dataset.return_summary()) # return_sumary() was used to avoid output None



