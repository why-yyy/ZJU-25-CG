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