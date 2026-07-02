def min_max (*royxat):#4 3 2 1 5
    min=royxat[0]
    max=royxat[0]
    for son in royxat:
        if son>max:
            max=son
        elif son<min:
            min=son
            
    return max,min 
print (min_max(4,3,2,1,5))




















