import threading
from reachy_mini import ReachyMini, ReachyMiniApp
from teleop import Teleop
import numpy as np


class ReachyMiniPhoneTeleop(ReachyMiniApp):
    custom_app_url: str | None = "https://0.0.0.0:8042"
    dont_start_webserver = True

    def run(self, reachy_mini: ReachyMini, stop_event: threading.Event):
        port = self.custom_app_url.split(":")[-1].split("/")[0]
        print(f"Starting Teleop server on port {port}...")

        def callback(pose, message):
            pose[:3, 3] *= 0.3
            reachy_mini.set_target(pose)

        teleop = Teleop(port=int(port))
        teleop.set_pose(np.eye(4))
        teleop.subscribe(callback)
        teleop.run()


if __name__ == "__main__":
    app = ReachyMiniPhoneTeleop()
    try:
        app.wrapped_run()
    except KeyboardInterrupt:
        app.stop()
