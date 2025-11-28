# blend two images using particles
import numpy as np
import cv2

def blend_images(img1, img2, t): # 进行线性插值混合，最简单的，不过生成出来的中间帧看起来更机械化一些
    return ((1 - t) * img1 + t * img2).astype(np.uint8)

def generate_particles(img1, img2, t, num_particles=10000): # 生成粒子混合图像，我感觉这个看起来效果不好，好奇的话也可以试一下
    h, w = img1.shape[:2] # image height and width

    # 随机采样粒子初始位置
    ys = np.random.randint(0, h, num_particles)
    xs = np.random.randint(0, w, num_particles)
    positions = np.stack([xs, ys], axis=1) # (num_particles, 2)，代表粒子的initial位置

    # 计算目标位置（线性插值） np.array([w, h])//2 代表中心位置
    target_positions = positions + t * (np.array([w, h]) // 2 - positions) # t=0时在原位置，t=1时在中心位置

    # 生成粒子图像
    canvas = np.zeros_like(img1) # 初始化空白画布用来绘制粒子
    for i in range(num_particles):
        x, y = target_positions[i].astype(int) # 目标位置转为整数
        x = np.clip(x, 0, w - 1) # 确保不越界
        y = np.clip(y, 0, h - 1) # 确保不越界
        # 双线性插值获取颜色值
        canvas[y, x] = img2[ys[i], xs[i]]

    return canvas

def generate_particles_blend(img1, img2, t, num_particles=45000, radius=1): # 改进版的粒子混合，粒子颜色是线性插值后的颜色，并且用圆点表示粒子，效果更好一些
    h, w = img1.shape[:2]
    ys = np.random.randint(0, h, num_particles)
    xs = np.random.randint(0, w, num_particles)
    positions = np.stack([xs, ys], axis=1)

    colors = ((1 - t) * img1[ys, xs] + t * img2[ys, xs]).astype(np.uint8)

    # 每个粒子从 img1 的位置移动到 img2 的对应位置
    target_positions = positions  # 起点
    end_positions = positions     # 终点（同样位置，但颜色来自 img2）

    # # 插值位置
    interp_positions = (1 - t) * target_positions + t * end_positions

    canvas = np.zeros_like(img1)

    for i in range(num_particles):
        x, y = interp_positions[i].astype(int)
        # x, y = positions[i].astype(int)
        x = np.clip(x, 0, w - 1)
        y = np.clip(y, 0, h - 1)

        # 插值颜色
        # color = ((1 - t) * img1[ys[i], xs[i]] + t * img2[ys[i], xs[i]]).astype(np.uint8)

        # 画圆点代替单像素
        # cv2.circle(canvas, (x, y), radius, color.tolist(), -1)
        # 或许方形像素点更好看？
        if radius <= 0:
            canvas[y, x] = colors[i]
        else:
            cv2.rectangle(canvas, (x - radius, y - radius), (x + radius, y + radius), colors[i].tolist(), -1)
    return canvas
