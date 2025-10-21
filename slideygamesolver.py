#le imports
import numpy as np
import random as rnadom #GAMBLECORE

#3D implementation after finish?

#basic grid making will change later
sizeX=5
sizeY=6
startSquare=(0,0)
data=np.zeros((sizeX,sizeY),dtype=int)
Sdata=data.copy()
print(data[7][1])
#test
data[1][0]=-1
data[2][0]=-1
data[1][5]=-1

#func upd
def updateSquares(px,py):
    dirs=[] #directions idk why i called it that
    for i in range(4):
            if px==0 and i==1:
                continue
            if py==0 and i==0:
                continue
            try:

                #^1; mentioned later in main program
                tx=(px+(i%2)*(-1)**(int(((i+1)/2))))
                ty=(py+((i+1)%2)*(-1)**(int(((i+2)/2))))

            
                if Sdata[tx][ty]>0:
                    Sdata[tx][ty]-=1
                    dirs.append((tx,ty))
            except IndexError: pass
    return dirs

def findLeastNeighbour(px,py):
    min=4
    for i in range(4):
            if px==0 and i==1:
                continue
            if py==0 and i==0:
                continue
            try:
                tx=(px+(i%2)*(-1)**(int(((i+1)/2))))
                ty=(py+((i+1)%2)*(-1)**(int(((i+2)/2))))

                if Sdata[tx][ty]<min:
                    dirs=[]
                    min=Sdata[tx][ty]
                    dirs.append((tx,ty))   
                elif Sdata[tx][ty]==min:
                    dirs.append((tx,ty))
            except IndexError: pass
    return rnadom.choice(dirs)


for x in range(sizeX):
    for y in range(sizeY):
        point=0
        if data[x][y]==-1:
            Sdata[x][y]=-1
            continue            #USE CONTINUE TO SKIP NOT PASS

        for i in range(4):  #checks all 4 adjacent cells if they are cells that are occupied
            if x==0 and i==1:
                continue
            if y==0 and i==2:
                continue
            try:
                #   ((i%2)*(-1)**(int(((i+1)/2))))  
                # thingy i wrote at 1:32am iterating through all adjacent cells using the numbers 0 to 3
                # slightly modified version for y asw
                if data[x+(i%2)*(-1)**(int(((i+1)/2)))][y+((i+1)%2)*(-1)**(int(((i+2)/2)))]==0:
                    point+=1
                    
            except IndexError: pass   #sketchy code that is less sketchy (i think)
        
        Sdata[x][y]=point
        
#it is currently  3:46 nothing i s worki
"""
for x in range(sizeX):  
    for y in range(sizeY):
        if Sdata[x][y]==1:
            amt+=1
"""
if True:#amt<=2:
    for x in range(sizeX):  
        for y in range(sizeY):
            if Sdata[x][y]==1:
                    Sdata[x][y]=0
                    startSqs=updateSquares(x,y)
elif True:#amt!=0: #no sol
    print("no sol")
                
else: #greedy sol
    ftLN=findLeastNeighbour(startSqs[0],startSqs[1]) #tuple btw
    startSqs=updateSquares(ftLN)
    Sdata[ftLN[0]][ftLN[1]]=0

            
print(Sdata)