import threading
import numpy as np
import cv2
from fasimo.vehicle.components.display import ImageDisplay

class ImageDisplayOpenCV(ImageDisplay):
    def __init__(self, width: int, height: int, window_name: str = "OpenCV Display"):
        super().__init__()
        self._width = width
        self._height = height
        self._framebuffer = np.zeros((height, width, 3), dtype=np.uint8)
        self._window_name = window_name

        self._running = False
        self._thread = None
        self._semaphore = threading.Semaphore(0)

    def get_width(self) -> int:
        return self._width

    def get_height(self) -> int:
        return self._height

    def get_framebuffer(self) -> np.ndarray:
        return self._framebuffer

    def _display_loop(self):
        cv2.namedWindow(self._window_name, cv2.WINDOW_AUTOSIZE)
        while self._running:
            # Wait until show() signals
            self._semaphore.acquire()

            if not self._running:
                break

            # Display current framebuffer
            cv2.imshow(self._window_name, self._framebuffer)

            # Required for OpenCV window updates
            key = cv2.waitKey(1) & 0xFF
            if key == 27:  # ESC closes
                break

        cv2.destroyWindow(self._window_name)

    def hook(self, vehicle:"Vehicle"):
        """Start the background display thread."""
        if self._thread is None or not self._thread.is_alive():
            self._running = True
            self._thread = threading.Thread(
                target=self._display_loop, daemon=True
            )
            self._thread.start()

    def show(self) -> None:
        """Trigger one frame update in the display loop."""
        if self._running:
            self._semaphore.release()

    def release(self):
        """Stop the display loop and close the window."""
        self._running = False
        # unblock if waiting
        self._semaphore.release()
        if self._thread is not None:
            self._thread.join(timeout=1.0)
            self._thread = None

    def compute(self):
        self.show()
