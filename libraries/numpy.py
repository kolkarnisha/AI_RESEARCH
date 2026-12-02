print("libraries")
print("most of jobs are in dataengineering, no datascientist roles , only data enginnering role is beiong merged " \
"soo if you want to get into particular map , application engineer , developer,data anayst , prepare one try to get oppoertunities" \
"most of them saying ai will layoff but no u wont u will get job when you have skills , one more thing we kept company end ciricullam" \
"which noo one has , we kept lot of stuff which is very importany")
''' now you are working for dataanalysth , manager told to analyze 10000 product , now your manager asked to find out profit thotal sales
now lets get in and slowly get into advanced python'''
'''find total , heighest,lowes, avg '''
sales=[10000,20000,89897,8765,89798989,987654]
total=0 
sum(sales)
max(sales)
min(sales)
sum(sales)//2
sum(sales)//len(sales)
#numpy - nuerical python (nd array )(n dimensional array )
'''its a python library 
used for numerical and mathematical computations
basically it supports multiple dimensional arrays(nd arrays)
it can operate on huge array data elements
it provides mathematical,stastical and linear algebra operations 
 '''
#numpy - nuerical python (nd array )(n dimensional array )
'''its a python library 
-->used for numerical and mathematical computations
-->basically it supports multiple dimensional arrays(nd arrays)
-->it can operate on huge array data elements
-->it provides  mathematical,stastical and linear algebra operations '''
#install numpy
#pip (python installer packages)
!pip install numpy
import numpy
print(numpy.__version__)
sales=[10000,20000,89897,8765,89798989,987654]
sales=[1,2,3,4,5,6,7]
print(sales)
print(type(sales))
print(sales*10)
#numpy array list

#numpy array list
sales=numpy.array([1,2,3,4,5,6,7])
print(numpy.__version__)
print(sales)
print(type(sales))
#create numpy arrays in multi dimension
import numpy
print("one dimensional array")
sales=numpy.array([1,3,4,5,68,9])
print(sales)
print(sales*100)
#2 dimensional array
sales=numpy.array([[1,2,3,4],[3,6,7,8]])
print(sales)
#arrayss using built in functions
''' whenever array containing zeros - zeros()'''
print(numpy.zeros(12))
#its important because 
print(numpy.ones(4))
#numbers from zero to 9
print(numpy.arange(10))
print(numpy.arange(1,7))
#linespace-equal value space between 1-10
#print(numpy.linspace(start,stop,nnumber)) with equally spaced
print(numpy.linspace(1,10,2))
sales=[1,2,3,4,5,6]
print(sum(sales),max(sales),min(sales), sum(sales)/2)
sales[4]
sales[2:4]
sales[0:5:2]  #string operations
#numpy array properties
import numpy as nisha
o=nisha.array([[10,20,30],[50,60,70]])
sales=numpy.array([1,2,3,4,5,6])
print(o)
print(o.ndim) #tells about dimension
print(o.shape) #tells you rows , columns 
#inomogenious shape - write equal no.of elemnts
print(o.size)
# print(o.dtpye)


import numpy as nis
#nummpy indexing and slicing 
#one dimension indexing ,9-memory location of the element array
t=nis.array([1,2,3,45,6])
print(t[3])
print(t[-4])
#slicing
#to breakdown array into multiple subarrays
t[1:5]
t[1::2]
t[::2]
''' companies will ask for 2 diension indexing'''
i=nis.array([[12,23,34,45,56,67,78,99],[21,32,43,54,65,76,87,98]])
print(i[0,0])
print(i[1,7])
#standardsytax=[aexes,element]
print(i[1,2])
#mathematical operations
revenue=nis.array([12,23,34,45,56,67,78,99])
print(revenue)
revenue+100
revenue//2
revenue%2
#stastical operations(functions)
#dataanalyst analyze or caluclate bussiness metrics
print(revenue)
nis.sum(revenue)
nis.min(revenue)
nis.max(revenue)
nis.mean(revenue)
nis.median(revenue)
nis.std(revenue)
#numpy filtering
h=revenue[revenue>20]
h=revenue[revenue==20]
h=revenue[revenue<20]
h=revenue[(revenue<80) & (revenue>40)]


print(h)
import numpy as np
salary = np.array([
    [30000, 35000, 40000],
    [45000, 50000, 55000],
    [32000, 38000, 42000],
    [60000, 65000, 70000],
    [28000, 33000, 37000]
])
print(salary)
g=["njishaghan",678.989,999999,"67867987",True,[12,78,89],{"k":"kolkar","n":"nisha"}]
print(g)
g=[10,20,30,40,50]
for i in g:
    f=i*3
    print(f)
print(g*2)
for i in range(len(g)):
    print(i)
for i in g:
    print(i*3)   #o(n) loop traversing every elements n times 
import numpy as np
g=np.array([10,20,30,40,50])
print(g)
print(g*3)   #o(1)  no traversal only just multipilcation
name="kolkar nisha"
for i in range(len(name)):
    print(i)
print(name*2)
for i in name:
    print(i*3)
name=np.array(["n","i","s"])
# print(name*3)

''' 1. builtin - already dfined
    2.user defined modules -.py files created by user to use variables ,classes, functions in another module or .py file
    3.third - party modules (libraries)- not there in inbuilt python but some developer or organization created'''
#operations of numpy
analytics=np.array([1,2,3,4,5,6,7,8,10])
print(analytics)
sales=np.array([[1,2,3,4],[5,6,7,8]])
print(sales)
#arrays using a builtin functions
print(np.arange(10))


