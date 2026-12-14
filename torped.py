import random

alap = 20*["~"]

gen = random.randint(0,16)
alap[gen] = 1
alap[ gen+ 1] = 1
alap[gen+2] = 1
alap[gen+3] = 1


hajo = alap.count(2)


while not(hajo == 4):
    tipp = int(input("Lövés helye (1-20): "))

        
    if alap[tipp-1] > 0:
        print("talált")
        alap[tipp-1] = 2 
    else:
        print("nem talált")
    print(alap)
    hajo = alap.count(2)
print("nyertél")


