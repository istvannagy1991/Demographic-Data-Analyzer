import demog_data_analyzer as dda
import pandas as pd
if __name__ == '__main__':
    column_names =[]
    with open("data/adult.names", "r") as f:
        for line in f:
            line = line.strip()
            
            # csak azokat a sorokat nézzük,
            # amik tartalmaznak ":" és nem kommentek
            if ":" in line and not line.startswith("|"):
                column_name = line.split(":")[0]
                column_names.append(column_name)
    column_names.append("salary")           
    sales = pd.read_csv("data/adult.data",header=None,names=column_names,skipinitialspace=True)
    
    print(dda.analyzer(sales))
    #print(sales.info())
    #print(sales["hours-per-week"])
        