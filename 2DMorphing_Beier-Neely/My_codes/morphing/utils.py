# 一些工具函数
import json
import cv2
from morphing.line import Line


# def load_image(path): # load image from given path，加载图像文件并且返回OpenCV格式的图像数据
#     return cv2.imread(path)

# 这样的load_image函数会自动缩小过大的图像，防止内存占用过高
def load_image(path, max_size=512):
    img = cv2.imread(path)  # load image
    h, w = img.shape[:2]    # get height and width
    if max(h, w) > max_size:
        scale = max_size / max(h, w)
        img = cv2.resize(img, (int(w * scale), int(h * scale))) # resize image if too large
    return img


def load_lines(path): # load line segments from JSON file，加载JSON格式的线数据并返回Line列表
    with open(path, 'r') as f:
        data = json.load(f)
    return [Line(p, q) for p, q in data]

def save_image(path, image): # save image to given path，保存图像到指定路径
    cv2.imwrite(path, image)

def ease_in_out(t): # ease-in-out function for smooth transitions，平滑过渡函数，符合slow-in and slow-out原则
    return t * t * (3 - 2 * t)