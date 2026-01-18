import os
import cv2

cap=cv2.VideoCapture(0)
if not cap.isOpened():
    print("Cannot open camera")
    exit()

directory='image/'
if not os.path.exists(directory):
    os.makedirs(directory)

os.makedirs('image/XYZ', exist_ok=True)


while True:
    _,frame=cap.read()
    
    count={
        'XYZ':len([[f for f in os.listdir('image/XYZ') if f.endswith('.png')]])

    }

    row=frame.shape[1]
    col=frame.shape[0]

    cv2.rectangle(frame, (0,40) , (300,400), (255,255,255),2)

    cv2.imshow('data',frame)
    cv2.imshow('ROI',frame[40:400,0:300])

    frame=frame[40:400,0:300]


    interrupt=cv2.waitKey(10)
    if interrupt & 0xFF==ord('XYZ'):
        cv2.imwrite(directory+'XYZ/'+str(count['XYZ'])+'.png',frame)
    if interrupt & 0xFF==ord('q'):
        break
cap.release()
cv2.destroyAllWindows()