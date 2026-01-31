import numpy as np

class PackingSolver:
    def __init__(self, bin_dims):
        self.bin_width, self.bin_height, self.bin_depth = bin_dims
        self.placed_boxes = []

    def can_place(self, x, y, z, w, h, d):
        # Check if box stays within bin boundaries
        if x + w > self.bin_width or y + h > self.bin_height or z + d > self.bin_depth:
            return False
        
        # Check for collisions with already placed boxes
        for (px, py, pz, pw, ph, pd) in self.placed_boxes:
            if not (x >= px + pw or x + w <= px or
                    y >= py + ph or y + h <= py or
                    z >= pz + pd or z + d <= pz):
                return False
        return True

    def find_position(self, w, h, d):
        # Simple Greedy Search: Bottom-Up, Left-to-Right
        for z in range(0, self.bin_depth):
            for y in range(0, self.bin_height):
                for x in range(0, self.bin_width):
                    if self.can_place(x, y, z, w, h, d):
                        return (x, y, z)
        return None

    def pack(self, boxes):
        # Sort boxes by volume (descending) - Heuristic
        boxes.sort(key=lambda b: b['w']*b['h']*b['d'], reverse=True)
        
        results = []
        for box in boxes:
            pos = self.find_position(box['w'], box['h'], box['d'])
            if pos:
                self.placed_boxes.append((*pos, box['w'], box['h'], box['d']))
                results.append({"name": box['name'], "pos": pos, "dims": (box['w'], box['h'], box['d'])})
        return results