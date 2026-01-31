import cv2 as cv
import numpy as np
import pyautogui

codec = cv.VideoWriter_fourcc(*"XVID")

fps = int(input("Enter FPS which you want: "))

resolution= (1920,1080)

filename = "recording.avi"


output = cv.VideoWriter(filename , fps=fps, fourcc=codec, frameSize=resolution,isColor=True)

cv.namedWindow("Live",cv.WINDOW_NORMAL)

cv.resizeWindow("Live", 720,480)

while True:

    img = pyautogui.screenshot()

    frame = np.array(img, dtype="uint8")

    frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)

    output.write(frame)

    if cv.waitKey(1) == ord(27):
        break


output.release()
cv.destroyAllWindows()

