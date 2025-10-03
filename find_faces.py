import cv2

alg = "haarcascade_frontalface_default.xml"

haar_cascade = cv2.CascadeClassifier(alg)

file = "lula-bolsonaro.jpg"

gray_img = cv2.imread(file, cv2.IMREAD_GRAYSCALE)
faces = haar_cascade.detectMultiScale(
    gray_img, scaleFactor=1.05, minNeighbors=2, minSize=(100, 100)
)

for x, y, w, h in faces:
    cropped_image = gray_img[y : y + h, x : x + w]
    target_file = "lula.png"

    cv2.imwrite(target_file, cropped_image)
