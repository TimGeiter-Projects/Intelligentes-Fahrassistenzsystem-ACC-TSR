from typing import Tuple, Optional, Callable
from time import time
from numpy.typing import NDArray
from numpy import expand_dims
from cv2 import VideoCapture, CAP_PROP_FPS, CAP_PROP_POS_FRAMES, CAP_PROP_FRAME_COUNT
from .imageSource import ImageSource

ResetCallback = Optional[Callable[[], None]]

class VideoImageSource(ImageSource):
    
    def __init__(self, file:str, asyn:bool, loop:bool, on_reset:ResetCallback=None):
        self.file:str = file
        self.mode:Tuple = (asyn, loop)
        self._on_reset:ResetCallback = on_reset
        self._capture:VideoCapture = None
        self._pstart:int = None # playback start time
        self._fps:float = None # playback speed in fps
        self._frames:int = None # number of frames in video
        self._framenr:int = 0
        
    def open(self):
        if self._capture is None:
            self._capture = VideoCapture(self.file)
            if self._capture:
                self._fps = self._capture.get(CAP_PROP_FPS)
                self._frames = self._capture.get(CAP_PROP_FRAME_COUNT)
            else:
                raise IOError("Unable to open cv2 video capture in open() method")
    
    def close(self):
        if self._capture is not None:
            self._capture.release()
            self._capture = None
            self._pstart = None
            self._fps = None
            self._frames = None
            self._framenr = -1
    
    def get_frame_counter(self) -> int:
        return self._framenr
    
    def _post_read(self, img) -> NDArray:
        self._framenr = (self._framenr + 1) % self._frames
        if self._framenr == 0 and self._on_reset:
            self._on_reset()
        return expand_dims(img, axis=0)

    def read(self):
        asyn, loop = self.mode
        if self._capture and asyn:
            
            # start playback timer
            if self._pstart is None:
                self._pstart = time()
                
            # find current frame
            deltime = time() - self._pstart
            absframe = int(deltime * self._fps)
            fnbr = int(absframe % self._frames)
            
            # stop playback if first loop finishes
            if not loop and fnbr != absframe:
                self.close()
                return None
            
            # seek frame
            self._capture.set(CAP_PROP_POS_FRAMES, fnbr)
            res, frame = self._capture.read()
            
            if res:
                return self._post_read(frame)
            else:
                # failed to get image - abort
                self.close()
                return None                         
            
        elif self._capture and not asyn:
            
            res, frame = self._capture.read()
            
            if res:
                return self._post_read(frame)
            else:
                # attempt to rewind
                if loop:
                    self._capture.set(CAP_PROP_POS_FRAMES, 0)
                    res, frame = self._capture.read()
                    
                    if res:
                        return self._post_read(frame)
                    
                # failed to get image - abort
                self.close()
                return None
            
        else:
            return None
        