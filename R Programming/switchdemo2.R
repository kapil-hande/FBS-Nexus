num1 <- as.numeric(prompt="Enter a number: ")
num2 <- as.numeric(prompt="Enter a number: ")
op <- readline(prompt="Enter operator: ")

result <- switch(
    op,
    "+" cat(a+b)
    "-" cat(a-b)
    "*" cat(a*b)
)
print(result)


