import cv2
import json
import os

points = [] # store clicked points

def click(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append([x, y]) # add to points list
        print(f"[Info] Point added: ({x}, {y})")

def annotate(image_path, output_json):
    global points
    points = [] # reset point list

    if not os.path.exists(image_path): # check if image path exists
        print(f"[FAIL] Image not found: {image_path}")
        return

    img = cv2.imread(image_path) # load image
    if img is None:
        print("[FAIL] Failed to load image.")
        return

    cv2.namedWindow("Annotator") # create window
    cv2.setMouseCallback("Annotator", click) # set click callback

    print("[MENU] 左键单击图像创建线段，每两次点击构成一条线段")
    print("[MENU] 按 'q' 键完成保存并退出")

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

    cv2.destroyAllWindows() # close window

    lines = [[points[i], points[i+1]] for i in range(0, len(points), 2) if i + 1 < len(points)] # 每两点组成一条线段
    with open(output_json, "w") as f: # save lines to JSON
        json.dump(lines, f, indent=2)

    print(f"[SUCCESS] 标注完成，已保存到 {output_json}")
