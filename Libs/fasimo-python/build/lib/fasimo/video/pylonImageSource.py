from typing import Dict
from logging import warning
from .imageSource import ImageSource

class PylonImageSource(ImageSource):
    
    def __init__(self, camID:int=0, config:Dict=None):
        
        # Only import pylon when needed, only present on fasimo
        from pypylon.pylon import InstantCamera, ImageFormatConverter
        
        self.camID:int = camID
        self._capture:InstantCamera = None
        self._convert:ImageFormatConverter = None
        self._strat = pylon.TimeoutHandling_ThrowException
        self._config = {
            "AcquisitionFrameRateEnable": True,
            "AcquisitionFrameRate": 30,
            "BslScalingEnable": True,
            "Width": 1024,
            "Height": 768
        } if config is None else config
        
    def open(self):
        from pypylon import pylon
        
        # enumerat CSI devices
        tlf = pylon.TlFactory.GetInstance()
        devices = tlf.EnumerateDevices()
        if self.camID < len(devices):
            device = tlf.CreateDevice(devices[self.camID])
            self._capture = pylon.InstantCamera(device)
        else:
            raise IOError(f"Invalid pylon camera index {self.camID} for devices: {devices} (only {len(devices)} present)")
        
        if self._capture is None:
            raise IOError("Unable to open pylon capture device")
        else:
            self._capture.Open()
        
        # configure capture
        for key, value in self._config:
            if hasattr(self._capture, key):
                attr = getattr(self._capture, key)
                try:
                    if hasattr(attr, "SetValue"):
                        attr.SetValue(value)
                    elif hasattr(attr, "Value"):
                        attr.Value = value
                    else:
                        warning(f"Cannot configure pylon capture: cannot set {key} to {value}")
                except Exception as e:
                    warning(f"Cannot configure pylon capture: unable to set {key} to {value}: {str(e)}")
            else:
                warning(f"Cannot configure pylon capture: no attribute {key}")
        
        # converter and start grabbing
        self._converter = pylon.ImageFormatConverter()
        self._converter.OutputPixelFormat = pylon.PixelType_BGR8packed
        self._converter.OutputBitAlignment = pylon.OutputBitAlignment_MsbAligned
        self._capture.StartGrabbing(pylon.GrabStrategy_LatestImageOnly)
        
    def close(self):
        if self._capture is not None:
            self._capture.Close()
            self._capture = None
            self._convert = None
    
    def read(self):
        if self._capture and self._capture.IsGrabbing():
            result = self._capture.RetrieveResult(5000, self._strat)
            if result.GrabSucceeded():
                image = self._convert.Convert(result).GetArray()
                return image
        return None
