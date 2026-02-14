from oop import Dataset

class NormalizedDataset(Dataset):
    def __init__(self,name,data):
        
       
        super().__init__(name,data)
        self.name = name
        self.data = list(data)
        self.data =self.normalize()

    def normalize(self):
        if len(self.data) == 0:
            return self.data
                 
        min_value = min(self.data)
        max_value = max(self.data)

        if max_value - min_value == 0:
            return self.data

        normalize = []
        for value in self.data:
            normalize.append((value - min_value) / (max_value - min_value))
        return normalize
        
    def __str__(self):
        return f"{self.data}"
            
    
        

dataset = NormalizedDataset("Training Data", [10, 20, 30, 40, 50])
print(dataset)