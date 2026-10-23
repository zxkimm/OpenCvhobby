import cv2

face_cascade = cv2.CascadeClassifier(r'C:\\Users\\HomePC\\AppData\\Local\\Programs\\Microsoft VS Code\\haarcascade_frontalface_default.xml')


image = cv2.imread(r'C:\Users\HomePC\Pictures\Saved Pictures\istockphoto-1368965646-612x612.jpg')

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=8, minSize=(30, 30))
for (x, y, w, h) in faces:
    cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)    
    


cv2.imshow('Faces', image)
cv2.imshow('Faces', image)
cv2.waitKey(0)
cv2.destroyAllWindows()