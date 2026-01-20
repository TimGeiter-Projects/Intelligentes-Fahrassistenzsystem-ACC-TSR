from os.path import isfile
from time import sleep
from numpy import array_equal, zeros, ones
from fasimo.video import VideoImageSource, WebcamImageSource, ScreenVideoSource
from fasimo.video import MJPEGVideoSource, MJPEGVideoSink

TESTVID_PATH = "tests/ressources/test.mp4"
TESTVID_FRAMES = 172
TESTVID_DURATION = 11.47

def test_video_present():
    assert isfile(TESTVID_PATH)

def test_video_image_source():
    
    assert isfile(TESTVID_PATH)
       
    src = VideoImageSource(TESTVID_PATH, False, False)
    src.open()
    img = src.read()
    src.close()
    
    assert img is not None
    assert img.shape == (1, 1046, 350, 3)
    
def test_video_image_source_no_loop_end():
    
    assert isfile(TESTVID_PATH)
       
    src = VideoImageSource(TESTVID_PATH, False, False)
    src.open()
    
    for _ in range(TESTVID_FRAMES):
        img = src.read()
        assert img is not None
    
    img = src.read()
    assert img is None    
        
    src.close()

def test_video_image_source_async_no_loop_end():
    
    assert isfile(TESTVID_PATH)
       
    src = VideoImageSource(TESTVID_PATH, True, False)
    src.open()
    
    img = src.read()
    assert img is not None
    
    sleep(TESTVID_DURATION + 1.0)
    
    img = src.read()
    assert img is None
         
    src.close()

def test_video_image_source_loop():
    
    assert isfile(TESTVID_PATH)
       
    src = VideoImageSource(TESTVID_PATH, False, True)
    src.open()
    
    frame0 = src.read()
    assert frame0 is not None
    
    for _ in range(TESTVID_FRAMES - 1):
        img = src.read()
        assert img is not None
    
    img = src.read()
    assert img is not None
    assert array_equal(frame0, img)
        
    src.close()
    
def test_video_webcam_source():
    """
    Test requires webcam to be connected (to /dev/video0)
    """

    src = WebcamImageSource(camID=0)
    src.open()
    img = src.read()
    src.close()
    
    assert img is not None
    assert img.shape[0] == 1 # Single image
    assert img.shape[-1] == 3 # three channels

def test_video_screen_source():

    box = (0, 0, 1024, 768) # assume primary screen at least 1024x768

    src = ScreenVideoSource(box)
    src.open()
    img = src.read()
    src.close()

    assert img is not None
    assert img.shape[0] == 1 # single image
    assert img.shape[-1] == 3 # bgr

def test_video_mjpeg_sink():
    # TODO: change test to conform to new model
    return

    sink = MJPEGVideoSink("mjpeg_test", bind="0.0.0.0", port=2204)
    sink.launch()

    sink.publish(zeros((600, 800, 3)))
    sleep(0.5)

    sink.publish(ones((600, 800, 3)) * 255)
    sleep(0.5)
    
    sink.shutdown()

def test_video_mjpeg_sink_source():
    # sudo lsof -i :2204
    # TODO: change test to conform to new model
    return

    sink = MJPEGVideoSink("mjpeg_test", bind="0.0.0.0", port=2204)
    sink.launch()

    src = MJPEGVideoSource("http://localhost:2204")
    src.open()

    sink.publish(zeros((800, 600, 3)))
    img = src.read()
    assert img is not None

    sink.publish(ones((600, 800, 3)) * 255)
    sleep(0.5) # give server some time to distribute image
    img = src.read() # clear lingering frame from buffer
    img = src.read()
    assert img is not None
    assert img[0, 0, 0, 0] >= 250 # fuzzy test because of jpeg artifacts
    assert img[0, 0, 0, 1] >= 250
    assert img[0, 0, 0, 2] >= 250 

    src.close()
    sink.shutdown()


