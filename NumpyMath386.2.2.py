# NUMPY MATH FUNCTIONS
import numpy as np

python_list= [1, 2, 3, 4, 5]
# Convert Python list to Numpy array
numpy_array= np.array(python_list)
print(numpy_array)
#----------------------------------------------------------------------------------------------------------------
# print the shape, size and data type of the array
oned_shape= numpy_array.shape
oned_size= numpy_array.size  
oned_type= numpy_array.dtype

print('Shape of the array: ', oned_shape)
print('Size of the array: ', oned_size)     
print('Data type of the array: ', oned_type)

arrl= np.array([[10,20, 30, 40]])
arr2= np.array([[2,4,6, 8]])

addition= arrl + arr2
print('Addition: ', addition)   

subtraction= arrl - arr2
print('Subtraction: ', subtraction)

multiplication= arrl * arr2
print('Multiplication: ', multiplication)

division= arrl / arr2
print('Division: ', division)
print('Data type of the division result: ', division.dtype) 

# --------------------------------------------------------------------------------------------------------
data = np.array([85, 90, 78, 92, 88, 85, 95])
# Find your mean, median, std, variance and range
mean = np.mean(data)
median = np.median(data)
std = np.std(data)
variance = np.var(data)
range_ = np.max(data) - np.min(data)

print('Mean: ', mean)
print('Median: ', median)
print('Standard Deviation: ', std)
print('Variance: ', variance)
print('Range: ', range_)


# Slicing and Indexing
sliced_array= numpy_array[0:3]
index_condition= numpy_array > 3
index_condition_array= numpy_array [numpy_array > 3]

print('Sliced Array: ', sliced_array)
print('OG Array: ', numpy_array)
print('Array-based on Condition: ', index_condition) 
print('Elements greater than 3: ', index_condition_array)

combine_results= numpy_array[1:4][numpy_array[1:4] > 3]
print('OG Array: ', numpy_array)
print('Combined Result: ', combine_results)

#--------------------------------------------------------------------------------------------------------
# Find the mean, median, std, variance and range of the following dataset
temperature_data = np.array([22.3, 23.1, 24.5, 25.8, 23.6, 26.7, 27.9, 29.2, 30.5, 24.7, 23.4, 22.1, 25.3, 26.4, 28.7, 29.8, 31.2, 32.4, 30.7, 29.5, 27.8, 26.6, 23.9, 22.5, 24.1, 25.7, 27.3, 29.6, 31.0, 33.1, 31.9])
mean_temp = np.mean(temperature_data)
median_temp = np.median(temperature_data)   
std_temp = np.std(temperature_data)
variance_temp = np.var(temperature_data)
range_temp = np.max(temperature_data) - np.min(temperature_data)

print('Mean Temperature: ', mean_temp)
print('Median Temperature: ', median_temp)
print('Standard Deviation of Temperature: ', std_temp)
print('Variance of Temperature: ', variance_temp)
print('Range of Temperature: ', range_temp)

# 
temp_in_f= (temperature_data*9/5) + 32
print('Temperature in Fahrenheit: ', temp_in_f)

hot_days= temperature_data[temperature_data > 30]
print('Hot temperature Days (Temperature > 30°C): ', hot_days)
print('Number of Hot Days (Temperature > 30°C): ', len(hot_days))

base_temp= 20
cooling_degree_total= np.sum(np.maximum(0, base_temp - temperature_data))
print('Total Cooling Degree Days: ', cooling_degree_total)
