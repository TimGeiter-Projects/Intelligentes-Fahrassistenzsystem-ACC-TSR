import cv2
import time
import numpy
import urllib.request
from .Error import Error

"""
FaSiMo Video Module
:version: 1.4
:author: Eileen Neumann
History:
Version 1.0 - Base Version
Version 1.1 - Added pylon support
Version 1.2 - Added screen capture support
Version 1.3 - Fixed video mode set incorrect bug
Version 1.4 - Added PYLON and FASIMO sources
"""

# Constants for external or internal use
VIDEO_ASYNC = "async"
VIDEO_SYNC = "sync"
SOURCE_FILE   = "file"
SOURCE_WEBCAM = "webcam"
SOURCE_SCREEN = "screen"
SOURCE_FASIMO = "fasimo"
SOURCE_PYLON  = "pylon"

# Module State
_video_source = None
_video_capture = None    # Video capture object (file, cam or stream)
_video_fps = None        # Frames per seconds of the video source
_video_playbackmode = None
_video_playback_frames = None
_video_playback_tstart = None
_video_playback_stopped = None
_web_app = None
_web_frame = None

"""
Start video playback from the given source. 
source -- the video source to playback, either: 
    SOURCE_FILE start video playback from a file (see file parameter)
    SOURCE_WEBCAM start video playback from a camera input (see camID parameter)
    SOURCE_FASIMO start video playback from the fasimo
    SOURCE_SCREEN start video playback by recording the screen
mode -- optional, default VIDEO_ASYNC. The video playback mode. Specifyes if
    the the video should run in background (VIDEO_ASYNC) or frame-by-frame
    (VIDEO_SYNC). Only applicable if the playback source is a file.
file -- optional, default None. Only applicable if the playback source is a file.
    Specifies the path to the file to play.
camID - optional, default 0. Only applicable if the playback source is a camera.
    The open-cv id of the camera to start playback from. Usually the first
    camera has ID 0 and each further camera takes on the id 2**n (where n is the
    number of the camera); however this might not be true depending on the 
    system configuration. 
"""
def play(source, mode=VIDEO_ASYNC, file=None, camID=0, box={"top": 0, "left": 0, "width": 1680, "height": 1050}):
    global _video_capture, _video_fps, _video_playbackmode, _video_playback_tstart, _video_playbackmode, _video_playback_frames, _video_playback_stopped, _video_source, _pylon_converter
    
    # stop old video source
    if _video_capture is not None:
        _video_capture.release()
    
    try:

        # open video source depending on file flag
        if source == SOURCE_FILE:

            _video_capture = cv2.VideoCapture(file)
            _video_fps = _video_capture.get(cv2.CAP_PROP_FPS)
            _video_playbackmode = VIDEO_SYNC

        elif source == SOURCE_WEBCAM:

            _video_capture = cv2.VideoCapture(camID)
            _video_fps = _video_capture.get(cv2.CAP_PROP_FPS)

        elif source == SOURCE_SCREEN:
            
            from mss import mss
            sct = mss()
            class MSSCapture:
                def read(self):
                    bgra8 = numpy.array(sct.grab(box), dtype=numpy.uint8)
                    rgb = cv2.cvtColor(bgra8, cv2.COLOR_BGRA2BGR)
                    return True, rgb

                def release(self):
                    pass

            _video_capture = MSSCapture()
            _video_fps = 30
            _video_playbackmode = VIDEO_SYNC

        elif source == SOURCE_PYLON:

            from pypylon import pylon
            class PylonCapture:

                def __init__(self):
                    # Enumerate CSI devices and open CAM0
                    tlf = pylon.TlFactory.GetInstance()
                    devices = tlf.EnumerateDevices()
                    self._pylon_capture = pylon.InstantCamera(tlf.CreateDevice(devices[camID]))
                    self._pylon_capture.Open()
                    self._pylon_capture.AcquisitionFrameRateEnable.SetValue(True)
                    self._pylon_capture.AcquisitionFrameRate.SetValue(50)
                    self._pylon_capture.BslScalingEnable.Value = True
                    self._pylon_capture.Width.Value = 1024
                    self._pylon_capture.Height.Value = 768
                    self._pylon_capture.StartGrabbing(pylon.GrabStrategy_LatestImageOnly)

                    # Create a pixel format converter with opencv output format
                    self._pylon_converter = pylon.ImageFormatConverter()
                    self._pylon_converter.OutputPixelFormat = pylon.PixelType_BGR8packed
                    self._pylon_converter.OutputBitAlignment = pylon.OutputBitAlignment_MsbAligned

                def read(self):
                    if self._pylon_capture.IsGrabbing():
                        grab_result = self._pylon_capture.RetrieveResult(5000, pylon.TimeoutHandling_ThrowException)
                        if grab_result.GrabSucceeded():
                            image = self._pylon_converter.Convert(grab_result).GetArray() # This is the mayor time contributor
                            return True, image
                        else:
                            return False, None

            _video_capture = PylonCapture()
            _video_fps = 0
            _video_playbackmode = VIDEO_SYNC

        elif source == SOURCE_FASIMO:

            class MJPEGCapture:

                def __init__(self, uri="http://10.42.0.217:2204"):
                    self.uri = uri
                    self.stream = urllib.request.urlopen(self.uri)
                    self.bytes = b''

                def read(self):
                    while True:
                        self.bytes += self.stream.read(4096)
                        a = self.bytes.find(b'\xff\xd8')
                        b = self.bytes.find(b'\xff\xd9')
                        if a != -1 and b != -1:
                            jpg = self.bytes[a:b+2]
                            self.bytes = self.bytes[b+2:]
                            i = cv2.imdecode(numpy.fromstring(jpg, dtype=numpy.uint8), cv2.IMREAD_COLOR)
                            return True, i 

            _video_capture = MJPEGCapture()
            _video_fps = 0
            _video_playbackmode = VIDEO_ASYNC

        else:
            raise Error(f"Error: source {source} is not a valid video source")

        if not _video_capture:
            raise Error("Unable to open video source")

        # set state of playback module for the selected source
        _video_source = source
        _video_playback_frames = 0
        _video_playback_tstart = time.time()
        _video_playback_stopped = False

    except cv2.error as e:
        raise Error("Error while opening video file. wrong format or path?", e) 

"""
Reads a frame from the video playback. Depending on playback mode this is either
the next frame in the video (VIDEO_SYNC) or the current frame in the playback 
(VIDEO_ASYNC). If playback was started and the last frame played this method
will return None. If this method is called and no playback has been started 
an exception will be thrown. Else this method will return a frame from the 
video source.
:return: A frame from the video source or None
:throws Error: If no playback has been started
"""
def read_frame():
    global _video_capture, _video_fps, _video_playback_frames, _video_playback_tstart, _video_playback_stopped
    if _video_capture is None:
        raise Error("Call Video.begin before using Video.read_frame")
    
    # skip frames if necessary (in async mode)
    if _video_playbackmode == VIDEO_ASYNC:
        tgt_frames = (time.time() - _video_playback_tstart) * _video_fps
        while _video_playback_frames < (tgt_frames - 1):
            _, _ = _video_capture.read()
            tgt_frames = (time.time() - _video_playback_tstart) * _video_fps
            _video_playback_frames += 1

    success, frame = _video_capture.read()
    if not success:
        # raise Error("Error while reading frame from video source")
        _video_playback_stopped = True
        return None
    else:
        return frame

"""
Starts a HTTP Server on the given port that serves a mjpeg-video stream. The 
stream can be accessed by requesting "/" from the server (for example: access
http://localhost:2204/). Initially the stream displays a blank (black) frame. If 
publish_frame is called successfuly the stream will display the frame that was
passed to it. This is method is only intended to serve as a debug tool and 
should not be used in production.
port -- optional, default 2204. The port to open the HTTP-Server on.
fps -- optional, default 20. The number of frames to playback each second (fps).
resolution -- optional, default (800, 600). The initial resolution of the video
    stream supplyed as a tuple composed of the horizontal and vertical
    resolution in pixel (width, height). Actual resolution during playback 
    depends on the published frames and can be changed  on the fly.
"""
def launch_webstream(port=2204, fps=20, resolution=(800, 600)):
    global _web_app

    from flask import Flask, Response
    import threading

    _web_app = Flask(__name__)
    def generator():
        global _web_frame

        # Initially display a back frame
        height, width = resolution
        publish_frame(numpy.zeros((width, height, 3), numpy.uint8))

        while True:
            time.sleep(1.0 / fps) # Cap FPS
            yield _web_frame

    @_web_app.route("/")
    def webapp_index():
        global _web_frame
        return Response(generator(),
            mimetype="multipart/x-mixed-replace; boundary=frame")

    threading.Thread(target = lambda: _web_app.run(host='0.0.0.0', port=port, 
        threaded=True)).start()

"""
Publishs a frame to the mjpeg-video stream. 
frame -- the frame to publish
:throws Error: if frame is None or if frame cannot be transcoded into
    the mjpeg-stream
"""
def publish_frame(frame):
    global _web_frame

    if frame is None:
        raise Error("Publish frame may not be none")

    retval, jpeg = cv2.imencode('.jpg', frame)
    if retval:
        bytez = jpeg.tobytes()
        _web_frame = (b'--frame\r\n'
                  b'Content-Type: image/jpeg\r\n\r\n' + bytez + b'\r\n\r\n')
