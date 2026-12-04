import cv2
import numpy as np

cap = cv2.VideoCapture("video1.mp4")

def masked(image,vertices):
    mask = np.zeros_like(image)
    match_mask_color = 255
    cv2.fillPoly(mask, vertices, match_mask_color)
    masked_image = cv2.bitwise_and(image, mask)
    return masked_image

def draw(image, lines):
    image=np.copy(image)
    blank_image = np.zeros((image.shape[0],image.shape[1],3),dtype=np.uint8)
    if lines is not None:
        for line in lines:
            x1,y1,x2,y2 =line.reshape(-1)[:4]
            cv2.line(blank_image, (x1,y1), (x2,y2), (255,0,0),thickness=10)
            
    img = cv2.addWeighted(image, 0.8, blank_image, 1, 0)
    
    return img
            
def process(image):
    heigth,width = image.shape[0],image.shape[1]    
    noktalar = [(0,heigth),(width/2,heigth/2),(width,heigth/2),(width,heigth)]
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    canny_image=cv2.Canny(gray_image, 250, 120)
    cropped_image = masked(canny_image, np.array([noktalar],np.int32))
    lines=cv2.HoughLinesP(cropped_image, rho=2, theta=np.pi/180, threshold=220,minLineLength=150 ,maxLineGap=5)
    # print(lines)
    draw_image = draw(image, lines)
    
    return draw_image

while True:
    success,img = cap.read()
    img = process(img)
    cv2.imshow("img", img)
    if (cv2.waitKey(20) & 0xFF) == ord("q"):
        break
    
cv2.destroyAllWindows()
cap.release()