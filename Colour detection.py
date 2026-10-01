import cv2
import numpy

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open camera")
    exit()

while True:
    ret, frame = cap.read()
    cv2.GaussianBlur(frame, (11,11), 0)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    # red_lower = numpy.array([0, 50, 50])
    # red_upper = numpy.array([10, 255, 255])
    # red_mask = cv2.inRange(hsv, red_lower, red_upper)

    green_lower = numpy.array([35, 30, 20])
    green_upper = numpy.array([85, 255, 255])
    green_mask = cv2.inRange(hsv, green_lower, green_upper)

    # blue_lower = numpy.array([100, 50, 50])
    # blue_upper = numpy.array([130, 255, 255])
    # blue_mask = cv2.inRange(hsv, blue_lower, blue_upper)
    kernal = numpy.ones((5, 5), "uint8")
    # cv2.morphologyEx(red_mask, cv2.MORPH_OPEN, kernal)
    # red_mask = cv2.dilate(red_mask, kernal)
    # res_red = cv2.bitwise_and(frame, frame, mask=red_mask)


    # green_mask = cv2.dilate(green_mask, kernal)
    cv2.morphologyEx(green_mask, cv2.MORPH_OPEN, kernal)
    res_green = cv2.bitwise_and(frame, frame, mask=green_mask)

    # blue_mask = cv2.dilate(blue_mask, kernal)
    # res_blue = cv2.bitwise_and(frame, frame, mask=blue_mask)




    # def get_biggest(countours, min_area=300):
    #     if not countours:
    #         return None
    #     biggest = max(countours,key=cv2.contourArea)
    #     if cv2.contourArea(biggest)< min_area:
    #         return None
    #     return biggest
    # contours, hierarchy = cv2.findContours(red_mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    # biggest_contour = get_biggest(contours)
    # if biggest_contour is not None:
    #     x, y, w, h = cv2.boundingRect(biggest_contour)
    #     frame = cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)
    #     cv2.putText(frame, "Red Colour", (x, y), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255))
    
            

    def get_biggest(countours, min_area=300):
           if not countours:
               return None
           biggest = max(countours,key=cv2.contourArea)
           if cv2.contourArea(biggest)< min_area:
               return None
           return biggest
    contours, hierarchy = cv2.findContours(green_mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    biggest_contour = get_biggest(contours)
    if biggest_contour is not None:
           x, y, w, h = cv2.boundingRect(biggest_contour)
           frame = cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
           cv2.putText(frame, "Green Colour", (x, y), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0))

    # contours, hierarchy = cv2.findContours(blue_mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    # for pic, contour in enumerate(contours):
    #     area = cv2.contourArea(contour)
    #     if area > 300:
    #         x, y, w, h = cv2.boundingRect(contour)
    #         frame = cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
    #         cv2.putText(frame, "Blue Colour", (x, y), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 0, 0))







        
    if not ret:
        print("Failed to grab frame")
        break

    cv2.imshow('Video', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break   


cap.release()
cv2.destroyAllWindows()


