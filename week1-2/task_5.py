import cv2
import numpy as np

# 1. 读取需要合成的两张图
panda = cv2.imread('pic/panda.jpeg')
board = cv2.imread('pic/board.jpg')

# 2. 获取 panda 原图的四个角点坐标 (左上, 左下, 右下, 右上)
h, w = panda.shape[:2]
pts_src = np.float32([[0, 0], [0, h], [w, h], [w, 0]])

# 3. 获取 board.jpg 中海报墙四角的目标坐标
# 注意：你需要用画图工具打开 board.jpg，找到海报框对应的四个角点！
# 顺序一定要与上面对应：左上, 左下, 右下, 右上
pts_dst = np.float32([[150, 100], [150, 300], [350, 250], [350, 120]]) # 演示坐标

# 4. 计算透视变换矩阵 M，并对熊猫图进行透视变换
M = cv2.getPerspectiveTransform(pts_src, pts_dst)
board_h, board_w = board.shape[:2]
warped_panda = cv2.warpPerspective(panda, M, (board_w, board_h))

# 5. 图像合成 (使用掩码 mask 将变形后的熊猫贴到背景上)
# 创建一个全黑的 mask，把海报目标区域涂白
mask = np.zeros(board.shape, dtype=np.uint8)
cv2.fillConvexPoly(mask, np.int32(pts_dst), (255, 255, 255))

# 取反操作得到背景部分的 mask_inv
mask_inv = cv2.bitwise_not(mask)

# 提取原始背景里除海报外的部分
board_bg = cv2.bitwise_and(board, mask_inv)
# 提取变形后熊猫图片中的海报部分
panda_fg = cv2.bitwise_and(warped_panda, mask)

# 将两部分相加得到最终结果
final_result = cv2.add(board_bg, panda_fg)

cv2.imshow('Task 5 - Poster Blend', final_result)
cv2.waitKey(0)
cv2.destroyAllWindows()