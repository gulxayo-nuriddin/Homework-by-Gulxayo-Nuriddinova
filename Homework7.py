def royxat_max(*royxat):
    if len(royxat)==1:
        return royxat[0]
    max=royxat_max(*royxat[1:])
    if royxat[0]>max:
        return royxat[0]
    else:
        return max
print(royxat_max(1,5,6,7,4))
    