from threading import Thread
from fasimo.platform import PlatformCapability
from fasimo.platform.caps.flask import FlaskMJPEG, FlaskMJPEGStream

class FlaskMJPEGTest(PlatformCapability):

    STREAM_NAME = "FlaskMJPEGTest"
    STREAM_DIMENSIONS = (800, 600)

    def __init__(self):
        super().__init__([FlaskMJPEG])
        self.stream:FlaskMJPEGStream = None
        self.thread:Thread = None
        self.running:bool = False

    def get_name(self) -> str:
        return "FlaskMJPEGTest"

    def _animate(self) -> None:
        import time
        import cv2
        import numpy as np

        width, height = self.STREAM_DIMENSIONS
        x, y = (400, 300)
        dx, dy = (5, 5)
        circle_radius = 20
        while self.running:
            # Create a black image
            img = np.zeros((height, width, 3), dtype=np.uint8)
            
            # Draw the circle
            cv2.circle(img, (x, y), circle_radius, (0, 255, 0), -1)
            
            # Update circle position
            x += dx
            y += dy

            # Bounce off edges
            if x - circle_radius <= 0 or x + circle_radius >= width:
                dx = -dx
            if y - circle_radius <= 0 or y + circle_radius >= height:
                dy = -dy

            self.stream.publish(img)
            time.sleep(0.05)
    
    def initialize(self, platform:"Platform") -> None:
        if self.thread is None and self.stream is None:
            
            streams = platform.get_capability(FlaskMJPEG)
            self.stream  = streams.start_stream(self.STREAM_NAME)

            self.running = True
            self.thread = Thread(target=self._animate)
            self.thread.start()

    def shutdown(self, platform:"Platform") -> None:
        if self.thread is not None and self.stream is not None:
            self.running = False
            self.thread.join()
            self.stream.stop()
