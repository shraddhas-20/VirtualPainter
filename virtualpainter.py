import numpy as np
import cv2
import os
import handtracking as ht

brushThickness = 15
eraserThickness = 100
xp , yp = 0, 0

folderPath = "/Users/shraddha/Downloads/Header"
myList = sorted(os.listdir(folderPath))
print(myList)

overlayList = []

for imPath in myList:
    image = cv2.imread(f'{folderPath}/{imPath}')
    overlayList.append(image)

print(len(overlayList))

header = overlayList[0]
drawColor = (92, 92, 205)

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

detector = ht.handDetector(detectioncon=0.5)

# White canvas
imageCanvas = np.ones((720,1280,3), np.uint8) * 255

#fullscreen window
cv2.namedWindow("Virtual Painter", cv2.WINDOW_NORMAL)
cv2.setWindowProperty(
    "Virtual Painter",
    cv2.WND_PROP_FULLSCREEN,
    cv2.WINDOW_FULLSCREEN
)

while True:

    #1.import image
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)

    #2.find hand landmarks
    img = detector.findHands(img)

    lmList = detector.findPosition(img, draw=False)

    if len(lmList) != 0:

        #tip of index and mid finger
        x1, y1 = lmList[8][1:]
        x2, y2 = lmList[12][1:]

        #3.check which fingers sre up
        fingers = detector.fingersUp()

        #4.if seelction mode(two fingers up)v--> select
        if fingers[1] and fingers[2]:

            xp, yp = 0, 0

            #checking forclick
            if y1 < 125:

                if 250 < x1 < 470:
                    header = overlayList[0]
                    drawColor = (147,20,255)

                elif 550 < x1 < 750:
                    header = overlayList[1]
                    drawColor = (255,144,30)

                elif 800 < x1 < 950:
                    header = overlayList[2]
                    drawColor = (50,205,50)

                elif 1050 < x1 < 1200:
                    header = overlayList[3]
                    drawColor = (0,0,0)

            cv2.rectangle(
                img,
                (x1, y1-25),
                (x2, y2+25),
                drawColor,
                cv2.FILLED
            )

        #5. if drawing mode --> index finger up
        if fingers[1] and not fingers[2]:
                #cursor on camera
                
            cv2.circle(img, (x1, y1), 15, drawColor, cv2.FILLED)

            if xp == 0 and yp == 0:
                xp, yp = x1, y1
            #cursor on white canvas

            if drawColor == (0,0,0):
                
                 cv2.line(img, (xp, yp), (x1, y1),
                         drawColor, eraserThickness)

                 cv2.line(imageCanvas, (xp, yp), (x1, y1),
                         (255,255,255), eraserThickness)
            else:
                cv2.line(img, (xp, yp), (x1, y1),
                         drawColor, brushThickness)

                cv2.line(imageCanvas, (xp, yp), (x1, y1),
                         drawColor, brushThickness)

            xp, yp = x1, y1

    #setting the header img
    img[0:125, 0:1280] = header
    imageCanvas[0:125, 0:1280] = header
    
    #TEMP DISPLAY imageCanvas
    
    displayCanvas = imageCanvas.copy()
    
    #draw eraser preview only for display
    
    if len(lmList) != 0:
        if drawColor == (0,0,0) and fingers[1] and not fingers[2]:
             cv2.circle(displayCanvas, (x1,y1), eraserThickness//2, (0,0,0), 2)

    # Combine camera and canvas
    combined = np.hstack((img, displayCanvas))

    # Get monitor size
    screen_w = 1440
    screen_h = 900

    # Resize to fit screen
    combined = cv2.resize(combined, (screen_w, screen_h))

    cv2.imshow("Virtual Painter", combined)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()