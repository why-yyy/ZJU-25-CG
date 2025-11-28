import numpy as np
import cv2
from morphing.line import Line

# def warp_image(image, lines_src, lines_dst, t):
#     h, w = image.shape[:2] # image height and width
#     warped = np.zeros_like(image) # initialize warped image, 初始是一个空白图像

#     lines_mid = [ls.interpolate(ld, t) for ls, ld in zip(lines_src, lines_dst)] # interpolate lines for current frame，存到lines_mid中

#     for y in range(h): # for each pixel in the image
#         if y % 50 == 0:
#             print(f"[Warping] Processing row {y}/{h}")
#         for x in range(w):
#             X = np.array([x, y], dtype=np.float32) # current pixel position
#             displacement = np.zeros(2) # 总displacement
#             weight_sum = 0 # weight和

#             for i in range(len(lines_src)): # for each line pair
#                 src = lines_src[i] # 源line
#                 dst = lines_mid[i] # 中间line

#                 u, v = get_uv(X, dst) # get (u, v) coordinates relative to the destination line
#                 X_src = src.p + u * (src.q - src.p) + v * np.array([-src.q[1] + src.p[1], src.q[0] - src.p[0]]) # map back to source line
#                 #####
#                 # src.p + u * PQ -> 得到在原线段上的投影点
#                 # v * perp -> 得到垂直偏移量，加上去得到最终点
#                 #####
#                 d = np.linalg.norm(X - dst.p) # distance from pixel to line start point
#                 weight = 1 / (d + 1e-6)**2 # weight based on distance（越近越大）

#                 displacement += weight * (X_src - X) # accumulate this line to the pixel weighted displacement
#                 weight_sum += weight

#             X_final = X + displacement / weight_sum # final pixel position after considering all lines
#             x_final, y_final = np.clip(X_final.astype(int), [0, 0], [w - 1, h - 1]) # ensure within image bounds
#             warped[y, x] = image[y_final, x_final] # 对应赋值到wraped_image里

#     return warped

# 使用更高效的方式实现warp_image，避免双重for循环
# 和上面的版本相同的部分，这里不再次做相同注释，仅针对优化部分做注释
def warp_image(image, lines_src, lines_dst, t):
    h, w = image.shape[:2]
    lines_mid = [ls.interpolate(ld, t) for ls, ld in zip(lines_src, lines_dst)]

    # 创建像素网格
    grid_x, grid_y = np.meshgrid(np.arange(w), np.arange(h)) # shape (h, w)
    coords = np.stack([grid_x, grid_y], axis=-1).reshape(-1, 2).astype(np.float32) # shape (h*w, 2)，也就是所有像素点的坐标列表（为了避免for）

    displacement = np.zeros_like(coords)
    weight_sum = np.zeros((coords.shape[0], 1), dtype=np.float32)

    for i in range(len(lines_src)): # for each line pair
        src = lines_src[i]
        dst = lines_mid[i]

        PQ = dst.q - dst.p
        length = np.linalg.norm(PQ)
        if length < 1e-6: # 如果线段长度太小，跳过
            continue

        # 计算 u, v
        P = dst.p
        Q = dst.q
        PX = coords - P
        PQ_norm = PQ / (length**2)

        u = np.dot(PX, PQ_norm)
        perp = np.array([-PQ[1], PQ[0]])
        v = np.dot(PX, perp) / length

        # 映射回 source line
        src_PQ = src.q - src.p
        src_perp = np.array([-src_PQ[1], src_PQ[0]])
        X_src = src.p + u[:, None] * src_PQ + v[:, None] * src_perp / np.linalg.norm(src_PQ)

        # 计算权重（越近越大）
        d = np.linalg.norm(PX, axis=1)
        # weight = 1 / (d + 1e-6)**2
        weight = (length**0.5) / (0.001 + d)

        weight = weight[:, None]

        # 累积位移和权重
        displacement += weight * (X_src - coords)
        weight_sum += weight

    coords_final = coords + displacement / weight_sum
    coords_final = np.clip(coords_final, [0, 0], [w - 1, h - 1])

    # 构造 remap 所需的 map_x, map_y，作为输入的映射表
    map_x = coords_final[:, 0].reshape(h, w).astype(np.float32)
    map_y = coords_final[:, 1].reshape(h, w).astype(np.float32)

    # 使用 remap 进行高效图像采样
    warped = cv2.remap(image, map_x, map_y, interpolation=cv2.INTER_LINEAR)

    return warped

# def get_uv(X, line): # return (u, v) coordinates of point X relative to line
#     PQ = line.q - line.p # vector
#     length = np.linalg.norm(PQ) # length of the line
#     if length < 1e-10: # length = 0
#         return 0, 0
    
#     u = np.dot(X - line.p, PQ) / (length**2) # projection onto line，投影到PQ上的比例
#     perp = np.array([-PQ[1], PQ[0]]) # 垂直向量（逆时针转90）
#     v = np.dot(X - line.p, perp) / length  # 垂直偏移量，投影到垂直方向上的距离
    
#     return u, v

