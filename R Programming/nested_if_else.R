# a <- as.numeric(prompt="Enter a number: ")
# a <- as.numeric(prompt="Enter a number: ")
a = 10
b = 20
c = 30
if (a>b)
{
    if(a>c)
    cat(a,"is biggest")
}else
{
    if(b>c)
    {
        cat(b,"is biggest",a)
    }else{
        cat(c,"is biggest")
    }
  
}