# count=0
# def name():
    
#     print("Hello Ayushman")
#     global count
#     count+=1
#     if  count<5:
#         name()
    
# name()
count=0
def recur():
    global count
    if count==4:
        return
    count+=1
    recur()
    print("Ayushman")
recur()