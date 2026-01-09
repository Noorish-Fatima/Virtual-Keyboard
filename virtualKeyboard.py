import cv2 
import HandTrackingModule as htm
import time
from pynput.keyboard import Key,Controller

cap=cv2.VideoCapture(0)
cap.set(3,1280)
cap.set(4,720)

detector=htm.HandDetector(detectionCon=0.8)

Keys=[['Q','W','E','R','T','Y','U','I','O','P'],
        ['A','S','D','F','G','H','J','K','L',';'],
        ['Z','X','C','V','B','N','M',',','.','/'],
        [' ','DEL']
]

displayText=""
isCaps=True
keyboard=Controller()

def drawAll(img,buttonList,lmList=None):
        global displayText,isCaps
        for button in buttonList:
            x,y=button.pos
            w,h=button.size
            if len(button.text)==1 and button.text.isalpha():
                char=button.text.upper() if isCaps else button.text.lower()
            else:
               char=button.text
            color = (255, 0, 255)

            if lmList:
                 bx,by=lmList[8][1],lmList[8][2]
                 if lmList and len(lmList) > 8:
           
                    if x<bx<x+w and y<by<y+h:
                        color = (175,0,175)
                        l, img, info = detector.findDistance(8, 12, img,draw=False)
                        print(l)
                        if l<40:
                            if char == "DEL":
                                keyboard.press(Key.backspace)
                                keyboard.release(Key.backspace)                       
                                displayText = displayText[:-1] 
                            elif char=="CAPS":
                                isCaps=not isCaps
                            else:
                                keyboard.press(char)
                                keyboard.release(char)
                                displayText +=char
                            color=(0,255,0)
                            cv2.rectangle(img, (x, y), (x + w, y + h), (255, 255, 255), cv2.FILLED)
                            time.sleep(0.3)

                    if char == "CAPS" and isCaps:
                        color = (0, 150, 255)

                    cv2.rectangle(img, (x, y), (x + w, y + h), color, cv2.FILLED)    

                    label = "SPACE" if char == " " else char.upper()
                    t_size = 2 if len(label) > 1 else 4
                    cv2.putText(img, label, (x + 10, y + 60), 
                                cv2.FONT_HERSHEY_PLAIN, t_size, (255, 255, 255), 4)

            cv2.rectangle(img,button.pos,(x+w,y+h),color,cv2.FILLED)
            cv2.putText(img,button.text,(x+15,y+60),cv2.FONT_HERSHEY_PLAIN,5,(255,255,255),5)

        cv2.rectangle(img,(80,550),(800,450),(175,0,175),cv2.FILLED)
        cv2.putText(img,displayText,(100,530),cv2.FONT_HERSHEY_PLAIN, 5,(255,255,255),5)

        return img

class Button():
    def __init__(self,pos,text,size=[85,85]):
        self.pos=pos 
        self.text=text
        self.size=size


buttonList=[]
for i in range(len(Keys)):
    for j,key in enumerate(Keys[i]):
        buttonList.append(Button([100*j+50,100*i+50],key))

buttonList.append(Button([50, 350], " ", size=[500, 85]))    # Space Bar
buttonList.append(Button([570, 350], "CAPS", size=[220, 85])) # Caps Lock
buttonList.append(Button([810, 350], "DEL", size=[180, 85])) # Delete Key

while True:
    success,img=cap.read()
    img=cv2.flip(img,1)
    img=detector.findHands(img)
    lmList=detector.findPosition(img)
    img= drawAll(img,buttonList,lmList)
    
           
    cv2.imshow('IMAGE',img)
    if cv2.waitKey(1)&0xFF==ord('q'):
        break

cap.release()
cv2.destroyAllWindows()