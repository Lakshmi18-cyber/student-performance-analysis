import numpy as np
import pandas as pd

df=pd.read_csv("stu.csv")
print("Values check:")
df=df.drop_duplicates()
print(df.isnull().sum())
print("-------------------------------------------------------------------------------------")


#Add New Columns

#create a total score column (math + reading + writing)
#Create an average score column (total / 3)

df["total score"]=df["math score"]+df["reading score"]+df["writing score"]
df["Average"]=df["total score"]/3


#round of the average score

r=np.array(df["Average"])
r=np.floor(r)
df["Average"]=r

print("New columns were added ")
print("total score and Average is added to file ")

#Grade Assignment
#Write a function that returns A / B / C / D / F based on average
#Apply it to create a grade column


def grade(avg):
    if avg>=90:
        return "Grade A"
    elif avg>=80:
        return "Grade B"
    elif avg>=70:
        return "Grade C"
    elif avg>=60:
        return "Grade D"
    elif avg>=50:
        return "Grade E"
    else:
        return "Fail"

df["grade"]=df["Average"].apply(grade)


print(df.to_string())
print("---------------------------------------------------------------------------------")
#NumPy Analysis
#Convert math score column to a NumPy array
#Find mean, median, std deviation, max, min

math_score=np.array(df["math score"])
print("Math score analysis:")
print("maximum math score:",np.max(math_score))
print("minimum math score:",np.min(math_score))
print("average math score:",np.mean(math_score))
print("std:",np.std(math_score))
print("median math score:",np.median(math_score))

print("--------------------------------------------------------------------------------------")



#gender counts
print("Gender Counts:")
c=df["gender"].value_counts()
print(c)
print("-------------------------------------------------------------------------------------")
#Grade counts

grade_a=len(df[df["grade"]=="Grade A"])
grade_b=len(df[df["grade"]=="Grade B"])
grade_c=len(df[df["grade"]=="Grade C"])
grade_d=len(df[df["grade"]=="Grade D"])
grade_e=len(df[df["grade"]=="Grade E"])
fail=len(df[df["grade"]=="Fail"])

print("grade Counts:")
print("grade A:",grade_a)
print("grade B:",grade_b)
print("grade C:",grade_c)
print("grade D:",grade_d)
print("grade E:",grade_e)
print("failed:",fail)
print("-------------------------------------------------------------------------------------")

#average sccore by gender

print("average score by gender:")
print(df.groupby("gender")["Average"].mean())
print("-------------------------------------------------------------------------------------")


#average score  by race/ethnccity

print("average score by race/ethnicity:")
print(df.groupby("race/ethnicity")["Average"].mean())
print("-------------------------------------------------------------------------------------")

#average score by parenttal level of education
print("average score by parental level of education:")
print(df.groupby("parental level of education")["Average"].mean())
print("-------------------------------------------------------------------------------------")


#average score by lunch test preparation
print("average score by lunch test preparation:")
print(df.groupby("lunch")["Average"].mean())
print("-------------------------------------------------------------------------------------")


#avearge score by course

print("average score by test preparation course:")
print(df.groupby("test preparation course")["Average"].mean())
print("-------------------------------------------------------------------------------------")

#export the file

df.to_csv("students_cleaned.csv", index=False)
print("File saved!")