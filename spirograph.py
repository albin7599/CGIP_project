import math
import tkinter as tk

def bresenham_circle_points(xc, yc, r):
    """
    Yields (x, y) coordinates for a circle centered at (xc, yc) with radius r
    using Bresenham's circle drawing algorithm.
    """
    x = 0
    y = r
    d = 3 - 2 * r

    def get_octant_points(cx, cy, x, y):
        points = []
        points.append((cx + x, cy + y))
        points.append((cx - x, cy + y))
        points.append((cx + x, cy - y))
        points.append((cx - x, cy - y))
        points.append((cx + y, cy + x))
        points.append((cx - y, cy + x))
        points.append((cx + y, cy - x))
        points.append((cx - y, cy - x))
        return points

    yield from get_octant_points(xc, yc, x, y)

    while y >= x:
        x += 1
        if d > 0:
            y -= 1
            d = d + 4 * (x - y) + 10
        else:
            d = d + 4 * x + 6
        yield from get_octant_points(xc, yc, x, y)

class SpirographApp:
    def __init__(self, root, width, height):
        self.root = root
        self.width = width
        self.height = height
        self.root.title("Spirograph Animation")
        
        self.canvas = tk.Canvas(root, width=width, height=height, bg="black")
        self.canvas.pack()
        
        # Pattern parameters
        self.R_orbit = 100
        self.r_draw = 60
        self.steps = 72
        self.current_step = 0
        self.center_x = width // 2
        self.center_y = height // 2
        
        # Start animation
        self.animate_next_circle()

    def draw_pixel(self, x, y, color):
        if 0 <= x < self.width and 0 <= y < self.height:
            # Drawing single pixels on canvas is slow if done one by one with create_rectangle
            # But for this animation speed, it might be acceptable visually or we can optimize if needed.
            # Using very small rectangles as pixels.
            self.canvas.create_rectangle(x, y, x+1, y+1, outline=color, fill=color)

    def animate_next_circle(self):
        if self.current_step >= self.steps:
            return # Animation finished

        i = self.current_step
        angle = 2 * math.pi * i / self.steps
        
        # Calculate center of the drawing circle
        xc = int(self.center_x + self.R_orbit * math.cos(angle))
        yc = int(self.center_y + self.R_orbit * math.sin(angle))
        
        # Vary color for visual effect (Rainbow-ish)
        r_val = int(127 + 127 * math.sin(angle))
        g_val = int(127 + 127 * math.sin(angle + 2*math.pi/3))
        b_val = int(127 + 127 * math.sin(angle + 4*math.pi/3))
        
        # Convert RGB to hex string for tkinter
        color_hex = f'#{r_val:02x}{g_val:02x}{b_val:02x}'
        
        # Draw circle at (xc, yc)
        # We collect points to potentially draw them in a batch or just iterate
        points = list(bresenham_circle_points(xc, yc, self.r_draw))
        
        # Optimization: drawing many tiny items on canvas can be slow. 
        # But let's stick to the pixel-by-pixel spirit of the original script.
        for x, y in points:
            self.draw_pixel(x, y, color_hex)
            
        self.current_step += 1
        
        # Schedule next frame
        # Adjust delay (ms) to control speed. 50ms seems reasonable.
        self.root.after(50, self.animate_next_circle)

def main():
    width, height = 800, 800
    root = tk.Tk()
    app = SpirographApp(root, width, height)
    root.mainloop()

if __name__ == "__main__":
    main()
