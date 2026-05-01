# General Numpy functions
import numpy as np

## Arrays in Numpy
## Single Dimensinal Array
a= np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(a)

a[-1:0:-1] # Reverse the array

## Multidimensional Array
multiDimArr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])

print(multiDimArr)

#Diffrerence from list to array
# can access multi dimensions using ordered pair
multiDimArr[2,2]

# To view data type of dataset
print('Data type of array is: ', a.dtype)
print('Data Shape/Dimensions: ', a.ndim)

# Dta type of array: int64
# Data Shape/Dimensions:  1

# to view data type of dataset
print('Data type of array : ', multiDimArr.dtype)
print('Data Shape/Dimensions: ', multiDimArr.ndim)
rows, cols= multiDimArr.shape
print('Rows: ', rows)
print('Columns: ', cols)

# Data type of array :  int64
# Data Shape/Dimensions:  2
# Rows:  3     
# Columns: 4

print(multiDimArr.shape) 

# arange to create quick numerical arrays (start, stop, step)
one_to_100 = np.arange(1, 101)
print(one_to_100)

arr= np.arange(1, 11)
print(arr)

# Arthmetic operations with numpy array
# Element wise operations
sum_arr= arr + 10
print(sum_arr)

sub_arr= arr - 4
print(sub_arr)

div_arr= arr / 2
print(div_arr)  

mul_arr= arr * 100
print(mul_arr)

# Aggregate functions
sum=np.sum(arr)
mean= np.mean(arr)
std= np.std(arr)
variance= np.var(arr)
median= np.median(arr)
minimum= np.min(arr)
maximum= np.max(arr)    

print('Sum: ', sum)
print('Mean: ', mean)
print('Standard Deviation: ', std)
print('Variance: ', variance)
print('Median: ', median)
print('Minimum: ', minimum)
print('Maximum: ', maximum)

# RESHAPING/TRANSPOSING NUMPY ARRAYS

matrix= np.array([[1, 2, 3], [4, 5, 6]])
print(matrix)

transposed_matrix= matrix.T
print(transposed_matrix)

reshaped_matrix= matrix.reshape(3, 2)
print(reshaped_matrix)

# Searching and Counting in Numpy Arrays

print(np.argmin(arr)) # index of minimum value
print(np.argmax(arr)) # index of maximum value

new_arr= np.array([1, 2, 3, 0, 5, 6, 7, 0, 0, 10])
print(np.count_nonzero(new_arr)) 
print(np.count_nonzero(new_arr)/len(new_arr)) 

fruitArr= np.array(['apple', 'banana', 'orange', 'apple', 'grape', 'banana'])
print(np.unique(fruitArr))  

CountryArr= np.array(['USA', 'Canada', 'USA', 'Mexico', 'Canada', 'USA'])
print(np.unique(CountryArr, return_counts=True))    

decade1= np.arange(1990, 1994)
decade2= np.arange(2000, 2004)
decade3= np.arange(2010, 2014)

# print(decade1)
# print(decade2)
# print(decade3)

allYears= np.concatenate((decade1, decade2, decade3))
print(allYears)
