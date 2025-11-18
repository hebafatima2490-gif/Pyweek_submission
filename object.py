import cv2
import ultralytics
from ultralytics import YOLO

model =YOLO('yolov11n.pt')
cap=cv2.VideoCapture(1)
while True:
    success, img=cap.read()
    cv2.flip(img,1,img)
    if not success:
        break
    results=model(img)
    annotated_frame=results[0].plot()
    cv2.imshow("OBJECT DETECTION",annotated_frame)
    if cv2.waitKey(1) & 0xFF==ord('q'):
        break
    cap.release()
    cv2.destroyAllWindows()