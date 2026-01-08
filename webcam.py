import cv2

cap = cv2.VideoCapture(0)
if not cap.isOpened():
  print("cannot open webcam")
  exit()

while True:
  ret, frame = cap.read()
  if not ret:
    print("cannot receive frame. Exit")
    break

  cv2.imshow('webcam', frame)

  # if you press 'm' of michael, stop displaying
  if cv2.waitKey(1) == ord('m'):
    break

cap.release()
cv2.destroyAllWindows()