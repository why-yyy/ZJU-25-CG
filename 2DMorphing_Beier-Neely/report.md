<div style="text-align: center;">
    <img src="screen_shots/cover.jpg" alt="cover" style="zoom:43%;">
</div>

<div align="left">
  <font face="楷体" size = 5>
      &nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp课程名称：</font><font face="楷体" size = 5><u>&nbsp&nbsp&nbsp计算机动画&nbsp&nbsp&nbsp</u>
  </font><br/><br/>
    <font face="楷体" size = 5>
      &nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp姓&nbsp&nbsp&nbsp&nbsp名：</font><font face="楷体" size = 5><u>&nbsp&nbsp&nbsp 王惠颖&nbsp&nbsp&nbsp</u>
  </font><br/><br/>
    <font face="楷体" size = 5>
      &nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp学&nbsp&nbsp&nbsp&nbsp院：</font><font face="楷体" size = 5><u>&nbsp&nbsp&nbsp计算机科学与技术学院&nbsp&nbsp&nbsp</u>
  </font><br/><br/>
    <font face="楷体" size = 5>
     &nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp专&nbsp&nbsp&nbsp&nbsp业：<u>&nbsp&nbsp&nbsp软件工程&nbsp&nbsp&nbsp</u>
  </font><br/><br/>
    <font face="楷体" size = 5>
      &nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp学&nbsp&nbsp&nbsp&nbsp号：<u>&nbsp&nbsp&nbsp3230105352&nbsp&nbsp&nbsp</u>
  </font><br/><br/>
    <font face="楷体" size = 5>
     &nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp指导教师：<u>&nbsp&nbsp&nbsp金小刚&nbsp&nbsp&nbsp</u>
  </font><br/><br/><br/>
    <center><font face="黑体" size = 5>
    报告日期: 2025年11月11日
  </font>
    </center>
</div>
<div STYLE="page-break-after: always;"></div>

<center>
    <font face="黑体" size=5>
        <b>浙江大学实验报告</b>
    </font><br/><br/><br/></center>
<div align="left"> 
    <font face="黑体" size=4>
         &nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp课程名称：<u>&nbsp&nbsp&nbsp&nbsp计算机动画&nbsp&nbsp&nbsp</u>实验类型:<u>&nbsp&nbsp&nbsp&nbsp综合&nbsp&nbsp&nbsp</u>
        </font><br/><br/>
    <font face="黑体" size=4>
         &nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp实验项目名称:<u>&nbsp&nbsp&nbsp&nbsp 基于线对的二维图像morphing+简单粒子系统
 &nbsp&nbsp&nbsp</u>
        </font><br/><br/><font face="黑体" size=4>
         &nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp学生姓名:<u>&nbsp&nbsp 王惠颖 &nbsp</u>专业: <u>&nbsp&nbsp软件工程&nbsp&nbsp</u>学号: <u>&nbsp&nbsp 3230105352 &nbsp&nbsp</u>
        </font><br/><br/><font face="黑体" size=4>
         &nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp同组学生姓名:<u>&nbsp&nbsp无&nbsp&nbsp  &nbsp&nbsp&nbsp</u>指导老师: <u>&nbsp&nbsp&nbsp&nbsp金小刚&nbsp&nbsp&nbsp&nbsp</u>
        </font><br/><br/><font face="黑体" size=4>
         &nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp&nbsp实验地点:<u>&nbsp&nbsp&nbsp曹光彪西-304 &nbsp&nbsp&nbsp</u>实验日期: <u>&nbsp&nbsp 2025年11月11日&nbsp&nbsp</u>
    </font><br/>
</div>
<div STYLE="page-break-after: always;"></div>


## 一、实验目的和要求

1. 掌握基于线对的图像变形算法实现，深入理解Beier-Neely图像变形算法

2. 理解粒子系统的物理模拟原理，将图像变形与粒子效果有机结合

3. 学会多技术融合的系统架构设计

4. 掌握动画效果的性能优化技巧


## 二、实验内容和原理

### 实验原理

#### Beier-Neely基于线对的图像变形原理

> [!NOTE]
> 参阅文章[基于特征线的图像变形](https://blog.csdn.net/hjimce/article/details/45531039)

首先我们考虑**单线段**如何对图像进行约束变形：

![](/screen_shots/BN.png)

给定源图像 Source Image，我们希望把源图像上的像素点P'、Q'位置移动到P、Q位置，那么其他的像素点的移动路径，则可以通过逆向映射的变形方法来求取其在 Source Image上的对应位置即可，于是我们可以列式：

![](/screen_shots/BN2.png)

其实原理就是通过保证目标点X相对于线段PQ的比例位置坐标(u,v)不变，转换成X'和P'Q'，就可以求解出相对位置关系相同的X'。

接下来就要扩展到**多线段**如何对图像进行约束变形：

简而言之，就是基于单线段的约束变形，通过**加权平均**的方法，得到由多线段控制的目标点位置。对于图上同时收到P1Q1、P2Q2两对线段影响的像素点X，首先需要采用单线段约束方法求出它相对于P1Q1、P2Q2的移动后位置X1'、X2'，然后进行一个加权平均：（权重的计算方法就是通过点X到线段的距离成反比的函数得到，

![](/screen_shots/BN4.png)

，其中 length 表示线段的长度，dist 表示点X到线段的最短距离）

![](/screen_shots/BN5.png)

> [!NOTE]
> 文章里给出的是简单的双线段约束，实际应用中是n线段约束的。

#### 双向前向映射变形原理

双向变形策略不是简单地将源图像变形为目标图像，而是让源图像和目标图像都向同一个**中间形状**变形，然后在中间形状空间进行颜色融合，实际上大部分我们所学习的 Morphing 都应用的这个原理。变形的流程为：

```
源图像 --前向变形--> 中间形状 <--后向变形-- 目标图像
                        ↓
                   颜色交叉溶解
```

#### 颜色交叉溶解原理

颜色交叉溶解是在形状对齐的基础上，通过**线性插值**实现颜色的平滑过渡。依赖于变形参数t从0到1的变化，源图像的颜色权重逐渐减小，而目标图像颜色权重相应增加，从而实现图像从源图像到目标图像的逐渐变换。颜色混合公式为：

```
Color_result = (1 - t) × Color_src + t × Color_dst
```

#### 粒子系统物理模拟原理

> [!NOTE]
> 参阅笔记[粒子系统（Particle Systems）](https://forliage.github.io/_posts/2025-08-21-Animation01.html)

粒子系统通过模拟大量微小粒子的运动来表现自然现象。每个粒子具有独立的生命周期、位置、速度和外观属性，每个属性由一个随机过程控制。本项目中，主要是通过控制粒子的位置、外观属性来实现粒子风格的渲染效果，由于用到的属性很简单，真正粒子系统的具体原理这里不作详细展开，可参考笔记中的详解。

#### 时间插值与动画序列生成原理

动画的生成实际上就是通过将一系列中间帧进行顺序播放，利用人眼的视觉残留特性造成动作连续的错觉。而时间插值则确保了帧与帧之间的平滑过渡。

### 实验内容

1. 图像识别与数据准备

2. 计算从源图像到目标图像的中间帧对应线对（由于逐像素循环过于低效，采用像素网格加速）

3. 进行源图像到中间图像的变形、目标图像到中间图像的变形

4. 对两方变形得到的图像进行插值，并通过粒子效果进行渲染（提供三种不同的渲染效果）

5. 生成中间帧序列，创建GIF动画

## 三、主要仪器设备

系统：Windows11

编译环境：Python3.13

IDE：VSCode

## 四、实验步骤与具体代码实现

> [!NOTE]
> 本项目算法和具体实现参考了两三份能找到的 github 代码（关键字'2D Morphing'）以及几篇文章，但实际的具体代码没有直接取用的部分，因此不单独列出 reference_code。

### 数据准备与预处理

1. 进行图像的加载与标准化

这部分代码放在 utils.py 文件中。首先需要准备好想要实现 Morphing 的两张对应图像，注意选择的图像尽量尺寸一致、大部分对应背景一致、
  
具体的 load_image() 代码如下：

```python
# 这样的load_image函数会自动缩小过大的图像，防止内存占用过高
def load_image(path, max_size=512):
  img = cv2.imread(path)  # load image
  h, w = img.shape[:2]    # get height and width
  if max(h, w) > max_size:
      scale = max_size / max(h, w)
      img = cv2.resize(img, (int(w * scale), int(h * scale))) # resize image if too large
  return img
```

2. 定义对应线段对

在进行线对的加载之前，需要先对原本的图像数据进行处理得到线对。这里我们选择人工手动来指定源图像和目标图像上的对应线对，整个 GUI 工具的实现代码放在了 \GUI_tool\ 目录下的 line_annotator.py 文件中，主要实现了一个提供 GUI 界面以手动进行图片线段标注的 annotate() 函数：

1) 创建出一个 GUI 窗口用来交互：

```python
cv2.namedWindow("Annotator")  # 创建显示窗口
cv2.setMouseCallback("Annotator", click)  # 绑定鼠标事件
```

2) 建立循环用来实时进行图像上的线段绘制，每完成一条线段的选点，就将该线段端点标红，而线段为绿色：

```python
while True:
    temp = img.copy() # copy image for drawing, 避免覆盖原图
    for i in range(0, len(points), 2):
        if i + 1 < len(points): # draw line if we have a pair
            cv2.line(temp, tuple(points[i]), tuple(points[i+1]), (0, 255, 0), 2) # 画线（绿色）
            cv2.circle(temp, tuple(points[i]), 3, (0, 0, 255), -1) # 端点1（红色）
            cv2.circle(temp, tuple(points[i+1]), 3, (0, 0, 255), -1) # 端点2（红色）

            # add line number
            mid_x = (points[i][0] + points[i+1][0]) // 2
            mid_y = (points[i][1] + points[i+1][1]) // 2
            cv2.putText(temp, str(i//2 + 1), (mid_x, mid_y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1) # 线段编号标记（蓝色）
    cv2.imshow("Annotator", temp) # show image with lines
    key = cv2.waitKey(1) # wait for key press
    if key == ord('q'): # 退出
        break
```

3) 保存数据，将点数据转化为线段列表并以JSON格式保存起来：

```python
lines = [[points[i], points[i+1]] for i in range(0, len(points), 2) if i + 1 < len(points)] # 每两点组成一条线段
with open(output_json, "w") as f: # save lines to JSON
json.dump(lines, f, indent=2)
```

以及一个对于鼠标输入的左键单击I/O信息进行判断的 click() 函数：

```python
def click(event, x, y, flags, param):
  if event == cv2.EVENT_LBUTTONDOWN:
      points.append([x, y]) # add to points list
      print(f"[Info] Point added: ({x}, {y})")
```
   
具体的 load_lines() 代码如下：

```python
def load_lines(path): # load line segments from JSON file，加载JSON格式的线数据并返回Line列表
  with open(path, 'r') as f:
      data = json.load(f)
  return [Line(p, q) for p, q in data]
```

### 基于线对的变形处理

> [!NOTE]
> 原本写了一个通过 for 循环嵌套依次遍历图上所有像素点的版本，但是由于最终运行效率实在太低，每一中间帧的产出需要大致30s，不得不放弃了这个版本，而采用现在利用 cv2.remap() 功能进行图像变形的版本。

这部分的代码放在 wraping.py 文件中。

1. 依据变形进度参数 t 来计算中间线段的位置

```python
h, w = image.shape[:2]
lines_mid = [ls.interpolate(ld, t) for ls, ld in zip(lines_src, lines_dst)]
```

2. 创建像素坐标网格，生成图像中所有像素的坐标列表，并初始化位移和权重

```python
# 创建像素网格
grid_x, grid_y = np.meshgrid(np.arange(w), np.arange(h)) # shape (h, w)
coords = np.stack([grid_x, grid_y], axis=-1).reshape(-1, 2).astype(np.float32) # shape (h*w, 2)，也就是所有像素点的坐标列表（为了避免for）

displacement = np.zeros_like(coords)
weight_sum = np.zeros((coords.shape[0], 1), dtype=np.float32)
```

3. 遍历线段对，处理每一段线段向量和长度，计算对应的(u,v)参数并映射回原图像坐标，计算其权重

1) 计算线段向量和长度

```python
PQ = dst.q - dst.p
length = np.linalg.norm(PQ)
if length < 1e-6: # 如果线段长度太小，跳过
    continue
```
简单相减得到PQ线段向量，再用 linalg.norm() 函数得到对应线段的长度绝对值。

2) 计算 (u,v)

```python
# 计算 u, v
P = dst.p
Q = dst.q
PX = coords - P
PQ_norm = PQ / (length**2)

u = np.dot(PX, PQ_norm)
perp = np.array([-PQ[1], PQ[0]])
v = np.dot(PX, perp) / length
```
PX为所有像素点到P点的向量，而perp则是线段PQ的垂直向量，有了这两个参数之后，就可以通过 u = (PX · PQ) / |PQ|² 算出像素在每条线段上的投影参数，通过 v = (PX · perp) / |PQ| 算出像素到每条线段的垂直距离。

3) 映射回原图像坐标

```python
# 映射回 source line
src_PQ = src.q - src.p
src_perp = np.array([-src_PQ[1], src_PQ[0]])
X_src = src.p + u[:, None] * src_PQ + v[:, None] * src_perp / np.linalg.norm(src_PQ)
```
src_perp 存储的是原线段的垂直向量，u[:, None] 这个表达式的作用是将u从一维数组变为列向量，使用(u,v)在原线段上计算对应点，主要是保持了相对于线段的局部坐标系。

4) 计算权重

```python
# 计算权重（越近越大）
d = np.linalg.norm(PX, axis=1)
# weight = 1 / (d + 1e-6)**2
weight = (length**0.5) / (0.001 + d)
weight = weight[:, None]
```
相较于原来的权重公式，本项目中选用的是 weight = √length / (0.001 + distance) 这样的计算方式（0.001用来防止除零），将权重的影响力大小提升的更大了，从而得到更加明显的渐变帧差别。

5) 累积位移和权重

```python
# 累积位移和权重
displacement += weight * (X_src - coords)
weight_sum += weight
```
X_src - coords 是当前线段造成的位移向量，乘以权重之后累加到总位移。

3. 得到最终坐标，构建重映射表，并利用 opencv 库的 remap() 函数进行高效的图像变形

```python
coords_final = coords + displacement / weight_sum
coords_final = np.clip(coords_final, [0, 0], [w - 1, h - 1])

# 构造 remap 所需的 map_x, map_y，作为输入的映射表
map_x = coords_final[:, 0].reshape(h, w).astype(np.float32)
map_y = coords_final[:, 1].reshape(h, w).astype(np.float32)

# 使用 remap 进行高效图像采样
warped = cv2.remap(image, map_x, map_y, interpolation=cv2.INTER_LINEAR)
```
clip() 用来确保坐标在图像边界内，应用先前计算好的总权重和位移量来进行加权平均，构建出完整的重映射表，从展平的坐标恢复为图像尺寸(h,w)，然后喂给 remap() 进行高效的图像变形。

### 颜色融合和粒子效果

这部分代码放在 blending.py 文件中。提供了三种不同效果的 blending 方法，可以得到不同风格的中间帧：

1. 线性插值混合

最基础的直接利用t参数进行插值来blending：

```python
def blend_images(img1, img2, t): # 进行线性插值混合，最简单的，不过生成出来的中间帧看起来更机械化一些
    return ((1 - t) * img1 + t * img2).astype(np.uint8)
```

2. 基础粒子混合

```python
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
```
注释内容对于算法的解释非常详细了，不做过多阐述。这个版本的渲染得到了一个基础的粒子混合效果，但是由于粒子移动方向单一、粒子数目较少、粒子大小太小等参数设置原因，最终得到的图像渐变视觉效果一般，于是再对于具体的粒子颜色混合、位移方向控制、形状、大小和数目控制进行修改，得到了最终的第三版。

3. 改进粒子混合

```python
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
```
这次采用了方形的像素绘制，使得最终呈现的效果更具有原本期待的科技感，并且通过反复调整粒子数目以及大小，成功得到了感觉还不错的渲染效果。

### 动画序列生成

1. 读取所有帧图像

```python
print("[INFO] 中间帧生成完成，开始创建GIF动画...")
frame_paths = [f"output_frame/frame_{i:03d}.png" for i in range(num_frames)] # read all frame paths
frames = [imageio.imread(p) for p in frame_paths] # read all frames
```
先通过 for 循环构建起帧文件路径列表，然后批量读取所有帧图像。

2. 首尾帧颜色空间转换

```python
img_s = cv2.cvtColor(img_s, cv2.COLOR_BGR2RGB)
img_t = cv2.cvtColor(img_t, cv2.COLOR_BGR2RGB)
```
因为OpenCV默认是BGR格式，所以原本是RGB格式的源文件和目标文件以帧形式录入的时候愮转换为BGR格式，否则会导致反色。

3. 构建GIF

```python
frames = [img_s] + frames + [img_t] # add source and target images at the ends，让GIF的效果看起来更好
imageio.mimsave("morphing.gif", frames, duration=0.2) # save as GIF
```
加上首尾帧之后再调用 imageio 库，就可以构建一个效果不错的渐变GIF图了。

### 主程序

主程序其实没有什么特别的思路，就是按顺序调用一遍上面写过的函数。

值得一提的是，因为根据上课学过的12条动画制作原则，我调整了时间参数t的计算方式，得到了符合 slow-in&slow-out 原则的中间帧。具体方法是：在t计算时没有简单将\[0,1]均分，而是通过在 utils.py 文件中定义的函数 ease_in_out()，得到了两端间隔小而中间间隔大的t参数变化效果。

下面附上 ease_in_out() 的具体代码实现：
```python
def ease_in_out(t): # ease-in-out function for smooth transitions，平滑过渡函数，符合slow-in and slow-out原则
  return t * t * (3 - 2 * t)
```

其他部分由于注释很详细了，这里就直接给出代码：

```python
# Main
import os
import imageio
import cv2
from GUI_tool.line_annotator import annotate
from morphing import load_image, load_lines, warp_image, generate_particles, save_image, ease_in_out, generate_particles_blend

os.makedirs("output_frame", exist_ok=True) # create output directory if not exists

print("[INFO] 加载图像...")
img_s = load_image("source_data/source.jpg") # 源图像
img_t = load_image("source_data/target.jpg") # 目标图像

# 进行新图像数据录入时需要解注释
# print("[INFO] 标注线段...")
# annotate("source_data/source.jpg", "source_data/lines_source.json") # 标注源图像线段
# annotate("source_data/target.jpg", "source_data/lines_target.json") # 标注目标图像线段

print("[INFO] 加载线段数据...")
lines_s = load_lines("source_data/lines_source.json") # 源line
lines_t = load_lines("source_data/lines_target.json") # 目标line

num_frames = 11 # total number of frames to generate，生成中间帧的数量

print("[INFO] 生成中间帧...")
for i in range(num_frames):
    raw_t = i / (num_frames - 1)
    t = ease_in_out(raw_t) # apply ease-in-out for smooth transition

    # wrap image，计算变形后的图像
    warp_s = warp_image(img_s, lines_s, lines_t, t) # wrap from source to target
    warp_t = warp_image(img_t, lines_t, lines_s, 1 - t) # from target to source
    print(f"[INFO] 图像变形完成，开始混合... t={t:.2f}")
    
    # 根据想要得到的不同混合效果，选择不同的混合方法
    # morphing = blend_images(warp_s, warp_t, t) # simple linear blend
    # morphing = generate_particles(warp_s, warp_t, t) # blend the two warped images
    morphing = generate_particles_blend(warp_s, warp_t, t) # improved particle blend

    save_image(f"output_frame/frame_{i:03d}.png", morphing) # save the morphing frame
    print(f"[INFO] 已保存中间帧 {i+1}/{num_frames}")

# Create GIF
print("[INFO] 中间帧生成完成，开始创建GIF动画...")
frame_paths = [f"output_frame/frame_{i:03d}.png" for i in range(num_frames)] # read all frame paths
frames = [imageio.imread(p) for p in frame_paths] # read all frames

# 注意要转成RGB格式，OpenCV默认是BGR格式，否则颜色会不对
img_s = cv2.cvtColor(img_s, cv2.COLOR_BGR2RGB)
img_t = cv2.cvtColor(img_t, cv2.COLOR_BGR2RGB)
frames = [img_s] + frames + [img_t] # add source and target images at the ends，让GIF的效果看起来更好
imageio.mimsave("morphing.gif", frames, duration=0.2) # save as GIF
print("[SUCCESS] GIF动画已保存为 morphing.gif")
```

## 五、实验数据记录和处理

> [!NOTE]
> 这部分主要是展示从图像到JSON格式的线对的数据转换成果，最后的成品展示在 六、实验结果与分析 中给出。

源图像和对应选择线对之后的JSON格式数据都存储在 /My_codes/source_data/ 文件夹下：

![](/screen_shots/source.png)

这里补充一下我选点时的顺序、方向示意图：

![](/screen_shots/lines.jpg)

## 六、实验结果与分析

### 实验结果展示

首先可以看一下中间帧，都在 /My_codes/output_frame/ 文件夹下：

![](/screen_shots/result.png)

以及利用10个中间帧+原图像生成的 GIF 动图，在 /MyCodes/ 文件夹下:

![](/My_codes/morphing.gif)

可以看到渐变效果还是挺丝滑的。

> [!NOTE]
> 为什么看起来有一个轻微的旋转效果:
> 通过下载 github 上其他的代码，把我的图像带入进行尝试，发现同样存在一个类似旋转的形状。综合判断之后，得出的猜测是，应该是因为两张图像的尺寸呢不一致，导致中间进行 Morphing 时插值得到的结果使得相同人物的位置存在一定的相对差异，并不是算法实现本身的问题。

### 分析

通过深入理解算法，以及参考 github 上相关的项目内容，我选用的Beier-Neely图像变形算法很好的得到了图像渐变的效果，并且利用了网格变形进行了变形加速，中间的渐变帧也没有什么问题，最后还用 Python 库里自带的 imageio 生成了不错的 GIF 图（参见[morphing.gif](./My_codes/morphing.gif)）。

## 七、实验感想与心得体会

这次的选题其实定的还挺迅速的，一开始上完 2D Morphing 这一章节就想着大作业做一个 2D Morphing 好了，然后选算法的时候，参考了 github 上的一些作品，对比了效果之后感觉相对容易实现的算法里，做基于线对的 Morphing 效果和效率要远远好于单纯基于网格的 Morphing，所以就选定了基于线对的二维图像 Morphing 这个主题，然后又选择了Beier-Neely图像变形算法，希望能够获得更好的渐变效果。但是实际实现当中，发现单纯的进行基于线对的变形计算实在是太慢了，所以创建了像素坐标网格来进行向量化操作，有效的避免了逐像素的计算循环。

至于后面的渲染效果，则是后来写完了普通的自然渐变之后，复习时看到粒子系统这一部分内容，萌生了是否可以将粒子扩散、聚拢的效果应用在这个 Morphing 过程中，从而呈现出类似于电子故障而导致的切屏效果的想法，于是修改了渲染器这一部分的代码，得到了最后的成品，代码中提供了三种可选的渲染效果。

其实一开始生成的 GIF 是跳色的，后来才知道是因为OpenCV默认是BGR格式，而我们正常的图片采用的都是RGB格式，直接把图片作为帧插入了 GIF 的生成中所以导致了颜色反转。

通过这个项目我更加清晰的理解了 2D Morphing 的几个步骤，以及真正去深入理解了线对是如何控制不同帧之间的变换的，并且将理论转化成为了实践。关于粒子系统的结合效果也是第一次把自己的想法和创新融入到课程作业中，虽然最后实现出来的没有我想象中那种科技感和艺术感，不过因为是自己灵机一动想出来的一个小创新点，做出来还是非常开心的。