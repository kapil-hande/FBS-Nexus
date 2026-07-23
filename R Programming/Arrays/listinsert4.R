data <- list(
    name= 'kapil',
    age =21,
    percentage = 67, 
    course='BCA'
)
# print(data$name)

# data$age <- 22
# print(data$age)

# data['age'] = 56
# print(data)

# data$location = 'Pune'
# print(data)

#Fetching elements 
# 3 ways 
# 1st way - index 
print(data[1])
#2nd way attribute name 
print(data$name)
#3rd way using attribute name with []
print(data[['name']])

#Edit values 
data[1] = 'Mahesh'
data$age = 25 
data['Course'] = 'MCA'
print(data)

#Adding elements 
data <- c(data, location = 'Pune')

#removing elements
data$age <- NULL
print(data)

data['course'] <- NULL
print(data)
