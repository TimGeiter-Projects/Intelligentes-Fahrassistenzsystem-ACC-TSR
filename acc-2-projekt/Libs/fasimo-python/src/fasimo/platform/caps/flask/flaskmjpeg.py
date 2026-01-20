from typing import Dict, Generator
from numpy.typing import NDArray
from json import dumps
from time import sleep
from cv2 import imencode
from fasimo.platform import PlatformCapability
from fasimo.platform.caps.flask import FlaskServer

class FlaskMJPEGStream:

    def __init__(self, fps:int=20, **kwargs) -> None:
        self.frame:str = ""
        self.fpslimit:int = fps

    def publish(self, bgr8:NDArray) -> bool:
        ok, jpeg = imencode(".jpg", bgr8)
        if ok:
            self.frame = b'--frame\r\n' +\
                b'Content-Type: image/jpeg\r\n\r\n' +\
                jpeg.tobytes() +\
                b'\r\n\r\n'
        return ok

    def stop(self) -> None:
        pass # TODO: implement flask stream stop method

    def generator(self) -> Generator[NDArray, None, None]:
        while True:
            yield self.frame
            sleep(1.0 / self.fpslimit)

class FlaskMJPEG(PlatformCapability):

    PATH_LIST = "/list"
    PATH_VIEW = "/view"

    def __init__(self, path:str="/streams"):
        super().__init__([FlaskServer])
        self.path:str = path
        self.app = None
        self.streams:Dict[str, FlaskMJPEGStream] = {}

    def get_name(self) -> str:
        return "FlaskMJPEG"

    def _request_list(self):
        from flask import make_response

        if self.app:
            keynames = {str(key): f"{self.PATH_VIEW}/{key}" for key in self.streams.keys()}
            response = make_response(
                dumps(keynames),
                200
            )
            response.headers.add("Access-Control-Allow-Origin", "*")
            response.headers.add("Access-Control-Allow-Headers", "*")
            response.headers.add("Access-Control-Allow-Methods", "*")
            response.mimetype = "application/json"
            return response

    def start_stream(self, name:str, **kwargs) -> FlaskMJPEGStream | None:
        from flask import Response

        # return none when stream name is in use
        if name in self.streams:
            return None

        # create and register stream object
        stream = FlaskMJPEGStream(**kwargs)
        self.streams[name] = stream

        # configure flask stream without decorator pattern
        def view_func():
            return Response(
                stream.generator(),
                mimetype="multipart/x-mixed-replace; boundary=frame"
            )

        endpoint_name = f"stream_view_{name}"
        self.app.add_url_rule(
            self.path + self.PATH_VIEW + "/" + name,
            endpoint=endpoint_name,
            view_func=view_func,
            methods=["GET"]
        )

        return stream

    def initialize(self, platform:"Platform") -> None:
        
        # resolve flask server
        flaskserver = platform.get_capability(FlaskServer)
        self.app = flaskserver.app

        # register list endpoint
        @self.app.route(self.path + self.PATH_LIST, methods=["GET"])
        def stream_list():
            return self._request_list()

    def shutdown(self, platform:"Platform") -> None:
        pass
