import os
import time

from queue import Empty
from dotenv import load_dotenv
from threading import Event
from openwakeword.model import Model
from functions.InputStream import SoundDevice

load_dotenv()
sd = SoundDevice()

DIR = os.getenv("DIR")

model = Model(
    wakeword_model_paths=[f"{DIR}/.venv/lib/python3.12/site-packages/openwakeword/resources/models/alexa_v0.1.onnx"]
)


class WakeWord():
    """A class to handle wake word detection using the OpenWakeWord model."""
    
    def __init__(self, audio_input):
        self.audio_input = audio_input
        self.wake_done = False
        self.wake_received = False
        self.predict = True
        self.stop_event = Event()

    def start(self):
        self.stop_event.clear()
        self.wake_done = False
        self.wake_received = False

    def stop(self):
        self.stop_event.set()

    def passive_wakeword_detection(self): # This will be in a thread in siriApp
        """Continuously listen for the wake word and set flags accordingly."""
        try:
            while not self.stop_event.is_set():
                if self.wake_received:
                    while not self.audio_input.wake_queue.empty():
                        self.audio_input.wake_queue.get_nowait()
                    
                    self.wake_done = False
                    self.wake_received = False
                
                try:
                    audio_frame = self.audio_input.wake_queue.get(timeout=0.1)
                except Empty:
                    continue
                
                predictions = model.predict(audio_frame)

                for _, score in predictions.items():
                    if score > 0.8:
                        self.wake_done = True
                        print("wake being detected")
                        time.sleep(0.1)

                        while not self.audio_input.wake_queue.empty():
                            self.audio_input.wake_queue.get_nowait()
                        
                        break

        except Exception as e:
            self.wake_done = False
            return f"ERROR: {e}"


if __name__ == "__main__":
    import time
    import threading

    wakeword = WakeWord()
    wakeword_detection = threading.Thread(target=wakeword.passive_wakeword_detection)

    wakeword_detection.start()


    while True:
        if wakeword.wake_done:
            print(True)
            wakeword.wake_done = False
        else:
            print(False)

        time.sleep(0.5)

