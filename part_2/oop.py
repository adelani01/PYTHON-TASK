

#Creating a class Dataset
class Dataset:

    def __init__(self,name,data):
        self.name =name
        self.data = list(data)

    
    def count(self):
        return len(self.data)

    def mean(self):
        if len(self.data) == 0:
            return None
        else:
            return sum(self.data) / len(self.data)
    
    def min_value(self):
        if len(self.data) == 0:
            return None
        else:
            return min(self.data)
    
    def max_value(self):
        if len(self.data) == 0:
            return None
        else:
            return max(self.data)

    #summary method for the required output

    
    # a copy of function to get summary using return
    def return_summary(self):
        return {
         "name": self.name,
         "count": self.count(),
         "mean": self.mean(),
        "min": self.min_value(),
        "max": self.max_value()
    }


        # # Prints summary
        # def summary(self):
        #     print(self.return_summary())

    def summary(self):
        print({
            "name"  : self.name ,
            "count" : self.count(),
            "mean"  : self.mean(),
            "min" : self.min_value(),
            "max": self.max_value()
        })


if __name__ == "__main__":
    dataset = Dataset("Training Data", [10, 20, 30, 40, 50])
    dataset.summary()



