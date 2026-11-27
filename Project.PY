import cv2
import numpy as np
import random

WIDTH, HEIGHT = 800,800
CELL = 12

cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, HEIGHT)



while True:
    ret, frames = cap.read()
    if not ret:
        break

    frames = cv2.resize(frames, (WIDTH,HEIGHT))
    frames = cv2.flip(frames, 1)
    gray = cv2.cvtColor(frames, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 100,200)
    snow_radius = 5
    black = edges * 0
    neon_line = cv2.merge([edges,edges,black])


    for col in range(WIDTH//CELL):
        x = random.randint(50,750)
        y = random.randint(0,800)

        cv2.circle(neon_line, (x,y), snow_radius, (255,255,255), -1)

    cv2.imshow('canvas', neon_line)

    key = cv2.waitKey(30) & 0xFF
    if key == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()





        



    
