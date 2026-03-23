import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision


class HandTracker:
    def __init__(self, model_path="assets/models/hand_landmarker.task"):
        self.mp_image = mp.Image
        self.mp_image_format = mp.ImageFormat

        base_options = python.BaseOptions(model_asset_path=model_path)
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            num_hands=1,
            min_hand_detection_confidence=0.6,
            min_hand_presence_confidence=0.6,
            min_tracking_confidence=0.6,
        )
        self.landmarker = vision.HandLandmarker.create_from_options(options)

    def process(self, frame_bgr):
        frame_rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)

        mp_image = self.mp_image(
            image_format=self.mp_image_format.SRGB,
            data=frame_rgb,
        )

        result = self.landmarker.detect(mp_image)

        if not result.hand_landmarks:
            return None, None

        hand_landmarks = result.hand_landmarks[0]
        h, w, _ = frame_bgr.shape

        thumb_tip_lm = hand_landmarks[4]
        index_tip_lm = hand_landmarks[8]

        thumb_tip = (thumb_tip_lm.x * w, thumb_tip_lm.y * h)
        index_tip = (index_tip_lm.x * w, index_tip_lm.y * h)

        return thumb_tip, index_tip

    def close(self):
        self.landmarker.close()