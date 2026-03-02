import cv2

# 1. 读取图像
img = cv2.imread('pic/number.jpg')

# 2. 设置要显示的文本及参数
# 注：OpenCV自带的putText不支持直接输出中文字符，若不引入PIL库，建议使用拼音或英文
text = "ID: 23122705"  # 请替换为你的真实学号
org = (50, 50)         # 文本左下角的坐标 (x, y)，定位在画面上部
font = cv2.FONT_HERSHEY_SIMPLEX # 字体类型
fontScale = 1          # 字体大小
color = (0, 0, 255)    # 颜色为红色 (OpenCV中是 B, G, R)
thickness = 2          # 线条粗细

# 3. 在图像上绘制文本
cv2.putText(img, text, org, font, fontScale, color, thickness, cv2.LINE_AA)

# 4. 显示结果
cv2.imshow('Task 2 - Add Student ID', img)
cv2.waitKey(0)
cv2.destroyAllWindows()