import cv2
import numpy as np

# 1. 读取图像
img = cv2.imread('pic/tree.jpg')

if img is None:
    print("错误：无法读取 tree.jpg，请检查路径。")
    exit()

# 2. 交互式选择源图像区域 (ROI)
print("👉 请在弹出的窗口中，用鼠标拖动框选左侧的树！")
print("👉 框选完成后，按键盘上的【Enter】或【空格】键确认。")

# 弹窗让用户自己画框，返回的 r 是一个包含 (x, y, w, h) 的元组
r = cv2.selectROI("Select the Tree", img, fromCenter=False, showCrosshair=True)
cv2.destroyWindow("Select the Tree")

# 将浮点数转换为整数
x, y, w, h = int(r[0]), int(r[1]), int(r[2]), int(r[3])

# 确保用户真的画了一个框（宽度和高度大于0）
if w > 0 and h > 0:
    # 提取你刚刚框选的树
    src_tree = img[y:y + h, x:x + w]

    # 创建一个全白的掩码，大小与你框选的区域一致
    mask = 255 * np.ones(src_tree.shape, src_tree.dtype)

    # 3. 设定克隆目标位置的中心点
    # 我们自动计算：将树种在整张图片大约四分之三宽度偏右的位置，高度保持原本的高度
    target_x = img.shape[1] * 3 // 4
    target_y = y + h // 2
    center = (target_x, target_y)

    try:
        # 4. 泊松无缝融合 (Seamless Cloning)
        # NORMAL_CLONE 会自动处理边缘，使其与右侧的背景颜色完美融合
        cloned_img = cv2.seamlessClone(src_tree, img, mask, center, cv2.NORMAL_CLONE)

        # 显示最终完美结果
        cv2.imshow('Task 4 - Cloned Tree (Perfect)', cloned_img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    except cv2.error as e:
        print("⚠️ 融合失败：你框选的树可能太大了，贴到右边时超出了图片的边界！")
        print("请重新运行，框选时尽量贴合树的边缘。")
else:
    print("⚠️ 你没有框选任何区域就按了确认哦！")