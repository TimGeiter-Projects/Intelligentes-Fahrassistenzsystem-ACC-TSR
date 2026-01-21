import numpy as np
from fasimo.vehicle.sensors.camera import CameraDatum, CameraSensor

class CameraDummy(CameraSensor):

    def __init__(self):
        super().__init__()
        self._datum = CameraDatum()
        self._datum.bgr_data = CameraDummy.make_test_image()

    def read(self) -> CameraDatum:
        return self._datum

    def compute(self) -> None:
        pass
    
    def report(self) -> str:
        return "CameraDummy Sensor"

    @staticmethod
    def make_test_image() -> np.ndarray:
        try: # compatibility mode, if import fails, fall back to black
            import cv2

            # Create blank image
            img = np.zeros((600, 800, 3), dtype=np.uint8)

            colors = [
                (0, 0, 255),      # Red
                (0, 165, 255),    # Orange
                (0, 255, 255),    # Yellow
                (0, 255, 0),      # Green
                (255, 0, 0),      # Blue
                (130, 0, 75)      # Purple (violet)
            ]

            # Draw vertical rainbow stripes
            stripe_width = 800 // len(colors)
            for i, color in enumerate(colors):
                x1 = i * stripe_width
                x2 = x1 + stripe_width
                cv2.rectangle(img, (x1, 0), (x2, 600), color, -1)

            # Center and sizes
            center = (400, 300)
            rect_size = 400
            circle_radius = 200

            # Rectangle coordinates
            x1, y1 = center[0] - rect_size // 2, center[1] - rect_size // 2
            x2, y2 = center[0] + rect_size // 2, center[1] + rect_size // 2

            # Draw rectangle (white outline, then black border)
            cv2.rectangle(img, (x1-2, y1-2), (x2+2, y2+2), (255, 255, 255), 3)
            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 0, 0), 2)

            # Draw circle (white outline, then black border)
            cv2.circle(img, center, circle_radius+2, (255, 255, 255), 3)
            cv2.circle(img, center, circle_radius, (0, 0, 0), 2)

            # Compute triangle touching circle at top
            angle = -90  # top
            points = []
            for i in range(3):
                theta = np.radians(angle + i * 120)
                x = int(center[0] + circle_radius * np.cos(theta))
                y = int(center[1] + circle_radius * np.sin(theta))
                points.append((x, y))
            triangle = np.array(points, np.int32)

            # Draw triangle (white outline, then black border)
            cv2.polylines(img, [triangle], isClosed=True, color=(255, 255, 255), thickness=3)
            cv2.polylines(img, [triangle], isClosed=True, color=(0, 0, 0), thickness=2)

            # Add black test text in lower center
            cv2.putText(img, "Test Image", (220, 570), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 0), 3, cv2.LINE_AA)

            return img
        except Exception as e:
            print(f"CameraDummy: Could not create test image, defaulting to white. Error: {e}")
            return np.ones((600, 800, 3), dtype=np.uint8) * 255
