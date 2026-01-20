from threading import Thread
from fasimo.platform import PlatformCapability

class FlaskServer(PlatformCapability):

    def __init__(self, appname:str, host:str="localhost", port:int=5000):
        super().__init__()

        # Server Configuration
        self.appname:str = appname
        self.host = host
        self.port = port

        # Runtime Instances
        self.app = None
        self.server = None
        self.thread:Thread = None

    def get_name(self) -> str:
        return "FlaskServer"

    def start_serving(self):
        self.server.serve_forever()

    def initialize(self, platform:"Platform") -> None:
        if self.thread is None and self.server is None:
            
            # import only when necessary
            from flask import Flask, Response
            from werkzeug.serving import make_server

            # create flask app
            self.app = Flask(self.appname)

            # launch flask in werkzeug server instance
            self.server = make_server(self.host, self.port, self.app, threaded=True)
            self.app.app_context().push()

            # start thread with flask app
            self.thread = Thread(target=self.start_serving, daemon=True)
            self.thread.start()

    def shutdown(self, platform:"Platform") -> None:
        if self.thread is not None and self.server is not None:
            self.server.shutdown()
            self.thread.join()
