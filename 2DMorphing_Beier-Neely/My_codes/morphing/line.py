# define __line segment with two endpoints p and q, __interpolation line method
# 定义特征线类与插值逻辑
import numpy as np

class Line: 
    def __init__(self, p, q): # define points and convert to numpy arrays, 定义每一个线对上的点并转换为numpy数组
        self.p = np.array(p, dtype=np.float32) # start point
        self.q = np.array(q, dtype=np.float32) # end point

    def interpolate(self, other, t): # linear interpolation between two lines, 线性插值得到中间线对(t代表第几帧)
        p = (1 - t) * self.p + t * other.p # interpolate start points
        q = (1 - t) * self.q + t * other.q # interpolate end points
        return Line(p, q) # return new Line instance for middle frame
