
def select(mums):
    for i in range(0,len(mums)):
        min_index=i
        for j in range(i+1,len(mums)):
            if mums[j]>mums[min_index]:
                min_index=j
        mums[min_index],mums[i]=mums[i],mums[min_index]
    return mums
mums=[1,3,5,4,2,7,9,6]        
res=select(mums)
print(res)    
