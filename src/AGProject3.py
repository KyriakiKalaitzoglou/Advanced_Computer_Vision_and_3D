import cv2
from cvzone.HandTrackingModule import HandDetector
import socket

# setup
width, height = 1280, 720
cap = cv2.VideoCapture(0)
cap.set(3, width)
cap.set(4, height)

detector = HandDetector(maxHands=1, detectionCon=0.8)

# UDP communication
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
serverAddressPort = ("127.0.0.1", 5052)  # same as Unity port

while True:
    success, img = cap.read()
    hands, img = detector.findHands(img)  # detect hands

    if hands:
        hand = hands[0]
        lmList = hand["lmList"]  # list of 21 landmarks
        data = str([int(coord) for point in lmList for coord in point])  # flatten all x,y,z
        sock.sendto(data.encode(), serverAddressPort)

    cv2.imshow("Hand Tracking", img)
    cv2.waitKey(1)
