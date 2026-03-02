import cv2

# 读取图像
img = cv2.imread('pic/parrot.jpg')

# 将彩色图像分离为 Blue, Green, Red 三个通道
b, g, r = cv2.split(img)

# 独立显示这三个单通道图像
cv2.imshow('Blue Channel', b)
cv2.imshow('Green Channel', g)
cv2.imshow('Red Channel', r)

cv2.waitKey(0)
cv2.destroyAllWindows()