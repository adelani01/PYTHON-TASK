
import sys
from pathlib import Path

# Add the project root folder to sys.path
sys.path.append(str(Path(__file__).resolve().parent.parent))


from part_2.oop import Dataset

class SimplePredictor(Dataset):
    def __init__(self,name,data):
        
       
        super().__init__(name,data)
        self.name = name
        self.data = list(data)
        

    def predict(self,data):

        mean = self.mean()

        # conditions for prediction:
        if data > mean :
            return "High"
        else:
            return "Low"


predictor = SimplePredictor("Training Data", [10, 20, 30, 40, 50])


print(predictor.predict(45))
print(predictor.predict(15))
