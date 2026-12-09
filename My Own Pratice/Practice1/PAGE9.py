# import pandas as pd
# std_data=[(1,"Anika",23,"Female","Howrah"),
#      (2,"Chittajit",24,"Male","Behala"),
#      (3,"Romit",23,"Male","DumDum"),
#      (4,"Ankita",21,"Female","Newtown"),
#      (5,"Anish",23,"Male","Chandannagar")]
# data_frame=pd.DataFrame(std_data,columns=["Student_id","Name","Age","Gender","Address"])
# print(data_frame)

# data_frame.head(2)
# data_frame.tail(2)
# data_frame.shape
# data_frame.columns()
# data_frame[["age","Address"]]
# data_frame.size
# data_frame.dtypes
# data_frame.values
# data_frame.index

# #selecting a single/multiple column
# print(data_frame[["Age","Gender","Address"]])

# #selecting a single/multiple row by index label
# print(data_frame.loc[[0,2,4]])

# #selecting a single/multiple rows by integer indexes
# print(data_frame.iloc[[0,2,4]])

# #filtering rows
# print(data_frame[data_frame["Age"]>21])

# #adding a new column with values to the dataframe
# data_frame["Phone_number"]=[10,20,30,40,50]
# print(data_frame)

# #deleting a column from a dataframe
# data_frame=data_frame.drop(columns=["Phone_number"])
# print(data_frame)










# try:
#     df=pd.read_csv("E:\MBA\MBA_-_BADS\Anika Jana\MBA\Excel\fitpulse_customers.csv")
#     print(df)
# except Exception as e:
#     print(e)
import numpy as np
arr=np.arrange(18)
length= len(arr)
possibilities=[]
pair_possibilities=[]

for i in range(2,length,1):
    if length%i==0:
        possibilities.append(i)
for i in possibilities:
    for j in possibilities:
        if (i * j) % length == 0 and (i * j) <= length:
            pair_possibilities.append([i, j])

print(possibilities)
print(pair_possibilities)