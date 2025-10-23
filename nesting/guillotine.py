from shapely.geometry import box

class GuillotineBin:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.free_rects = [(0,0,width,height)]
        self.placed = []

    def place(self, w, h):
        for i, (x,y,fw,fh) in enumerate(self.free_rects):
            if w <= fw and h <= fh:
                self.placed.append({'x':x, 'y':y, 'w':w, 'h':h})
                self.free_rects.pop(i)
                self.free_rects.append((x+w, y, fw-w, h))
                self.free_rects.append((x, y+h, fw, fh-h))
                return x, y
        return None
