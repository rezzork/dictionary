dic = {'codingal':2,'is':2,'the':2,"best":2}
print("the orignial dictionary:"+str(dic))
k = 2
res = 0
for key in dic:
    if dic[key] == k:
        res = res + 1
print("frequency of k is:"+str(res))
