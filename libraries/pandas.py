''' panadas- data manipulation, data handling, data importing, data exporting 
in simple data handling third party library
'''
#why we need pandas
''' 1d, 2d, 3d arrays but in companies a very little amount of work with arrays 
data frame - a dataset table like strucure hving coluns and rows
operations in pandas insteda of they will ask why we need panda 
for suppose we are handling a rapido , every one has to store dataa , now imagine what type of data exacty we have too store 
 vehicle detais, driver details, lisence, pickup,'''



''' sql data importing, data exporting, data manipulation, 
data handling, data cleaning, data analysis, data visualization
but in pandas we can make sql work easy

'''
!pip install pandas


pip install openpyxl



# !pip install pandas   these are prerequisites
# pip install openpyxl
import pandas as nisha
#lets dicuss about the series and data frames
# a series is one dimensional labeled data sttructure
#a=numpy.array([1,2,3,4,5])  this is one dimensional datastructure
j=nisha.Series([1,2,3,4,5])  #indexed labeled data structure
print(j)
''' DIFFERENCE BETWEEN NUMPAY AND SERIES ARRAY
numpy array doesnt have labelling or indexing
series are labeled and indexed one dimensional structure'''
#series where 0,1,2,3.. are indexes and 1,2,3 arevalues and int64 is datataype
#mentioning indexes to series 
''' here we can keep indexes manually for series'''
sunny=nisha.Series([1,2,3,4,5],index=[10,20,30,40,50])
#we should give same proportion of length and indexes , it should match with length soo no error
print(sunny)



''' # ***data frame***
### it defines with two dimensional labelled data strucure with rows and colums
## *important interveiw question difference beteen tables and dataframe*
##### tables are without label/indexing just a rows and column structure whereas dataframes will have'''

''' DATA FRAME'''
# example of dataframe
g={"products":["mobile","laptop","biscuits"],"price":["20k","89k","10$"]}
print(g)
p=nisha.DataFrame(g)
print(p)
''' each row reprsents a record, 
   similarly a each column represents a variable or key
   each cell contains a value
   '''

# real time dataset
# creating a dataset for our business
import pandas as nzj
print(nzj.__version__)
data={"order_id":[100,101,102,103,104,105],
      "customer":["nis","nisha","taj","zareentaj","nishazareentaj","niza"],
      "category":["shopping","grocries","online_shopping","electronics","snacks","furniture"],
      "products":["mobile","dal","door_curtain","air conditioner","chocolates","sofaset"],
      "quantity":[1,"1kg",2,1,10,1],
      "city":["bangalore","hyderabad","bkk","delhi","bkk","mpl"]}
data=nzj.DataFrame(data)
print(data)
#data inspection
''' inspection is nothing but like a data understnding before generating values
like revenue and sales etc'''



import pandas as pd

data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Customer": [
        "Rahul", "Priya", "Arjun", "Sneha",
        "Rahul", "Kiran", "Priya", "Varun"
    ],
    "City": [
        "Bangalore", "Hyderabad", "Chennai", "Bangalore",
        "Hyderabad", "Chennai", "Bangalore", "Pune"
    ],
    "Category": [
        "Electronics", "Fashion", "Electronics", "Furniture",
        "Fashion", "Electronics", "Furniture", "Fashion"
    ],
    "Product": [
        "Laptop", "Shoes", "Mobile", "Chair",
        "Shirt", "Headphones", "Table", "Watch"
    ],
    "Price": [50000, 2500, 20000, 8000, 1500, 3000, 6000, 4000],
    "Quantity": [1, 2, 1, 2, 3, 2, 1, 2],
    "Status": [
        "Delivered", "Delivered", "Pending", "Delivered",
        "Cancelled", "Delivered", "Delivered", "Pending"
    ]
}

df = pd.DataFrame(data)

# print(df)
df.head()  # Display the first 5 rows
df.tail()
df.head(2)
df.tail(3)
df.shape  # dont write brackets , typeerror - tuple object
df.columns #returns column names 
df.info()  # returns all information
df.describe
df.aggregate
df.cummax
df.align
df.describe()
df["City"]
# df[["City"],["Status"],["Quantity"]]
print(df[["City", "Price", "Status"]])

print(df[["City", "Price", "Status"]]) # keep in double squared brackets











