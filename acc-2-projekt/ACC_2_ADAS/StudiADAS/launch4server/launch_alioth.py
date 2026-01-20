import argparse
from fasimo_serve.server import Server

HOSTNAME = "0.0.0.0"

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--video",
        dest="video",
        default="Videos/demo_1.mkv",
        help="Path to video file (used in videosim mode)",
    )
    return parser.parse_args()
    
if __name__ == "__main__":
    args = parse_args()
    videofile:str = str(args.video)
    Server(f"python3 main.py --mode videosim --video {videofile} --host 0.0.0.0",
            connect_url=f"http://alioth.ki-rollout.hochschule-trier.de:5000",
            public_url="http://alioth.ki-rollout.hochschule-trier.de:9090",
            host=HOSTNAME, port=9090).serve()
