#Adatelemzés pandaval, demografiai adatokkal
import pandas as pd

def analyzer(sales):
    race_count=sales['race'].value_counts()
    avergare_age_men = int(sales[sales["sex"]=="Male"]["age"].mean())
    bachelor_degree_percent = round(len(sales[sales["education"]=="Bachelors"])/len(sales)*100,1)
    advanced_education_more_50 = round(((sales["education"].isin(["Bachelors","Masters","Doctorate"])) & (sales["salary"]==">50K")).mean()*100, 1)
    noadvanced_education_more_50 = round(((~sales["education"].isin(["Bachelors","Masters","Doctorate"])) & (sales["salary"]==">50K")).mean()*100, 1)
    min_num_of_hour = sales["hours-per-week"].min()
    rich_percentage = round(((sales["hours-per-week"] == sales["hours-per-week"].min()) & 
                             (sales["salary"] == ">50K")).mean() * 100,2)
    
    rich = sales["salary"] == ">50K" 
    rich_percentage_by_country = (sales[rich].groupby("native-country")["salary"].count() / sales.groupby("native-country")["salary"].count() * 100).round(1) 
    highest_country = rich_percentage_by_country.idxmax()
    highest_percentage = rich_percentage_by_country.max()
    
    india_rich = sales[(sales["native-country"] == "India") & (sales["salary"] == ">50K")]
    top_occupation = india_rich["occupation"].value_counts().idxmax()

    return {"race_count":race_count,
            "avergare_age_men":avergare_age_men,
            "bachelor_degree_percent":bachelor_degree_percent,
            "advanced_education_more_50":float(advanced_education_more_50),
            "noadvanced_education_more_50":float(noadvanced_education_more_50),
            "min_num_of_hour":int(min_num_of_hour),
            "rich_percentage":float(rich_percentage),
            "highest_country":highest_country,
            "highest_percentage":float(highest_percentage),
            "top_occupation":top_occupation}




