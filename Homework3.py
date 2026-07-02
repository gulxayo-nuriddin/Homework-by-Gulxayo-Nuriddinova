def list (*nimadir):
    yigindi=0
    count=0
    for son in nimadir:
        yigindi+=son
        count+=1
    return yigindi/count
print(list(10,20,30,40))
