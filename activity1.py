dict = {'id1' :{'name':'joy','grade':'nonspecifiend','age':2,'species':'dog' },'id2':{'name':'leela','grade':11,'age':16,'species':'human'}}
result={}
for key,value,in dict.items():
    if value not in result.values():
      result[key]=value

print(result)


