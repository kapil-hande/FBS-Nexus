def binarySearch(searchEle):
    beg = 0
    end = len(li) - 1

    while (beg <= end):
        mid = (beg + end) // 2
        if (li[mid] == searchEle):
            return mid
        
        elif (li[mid] < searchEle):
            beg = mid + 1

        elif (li[mid] > searchEle):
            end = mid - 1

    else:
        return -1

li = [10,20,30,40,50] 
ele = int(input("Enter element to search: "))
res = binarySearch(ele)

if (res!= -1):
    print(f"{ele} is present at {res}")
else:
    print(f"{ele} is not present")