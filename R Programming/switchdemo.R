num <- as.numeric(readline(prompt="Enter a number: "))
result <- switch(
    num,
    "One",
    "Two",
    "Three",
    "Four"
)

print(result)