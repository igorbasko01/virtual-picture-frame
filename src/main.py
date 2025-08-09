# Simple webcam capture and display using OpenCV
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision


BaseOptions = mp.tasks.BaseOptions
FaceDetector = mp.tasks.vision.FaceDetector
FaceDetectorOptions = mp.tasks.vision.FaceDetectorOptions
FaceDetectorResult = mp.tasks.vision.FaceDetectorResult
VisionRunningMode = mp.tasks.vision.RunningMode

frames_count = 0
latest_result: FaceDetectorResult = None


# DetectionResult(detections=[Detection(bounding_box=BoundingBox(origin_x=569, origin_y=294, width=324, height=324), categories=[Category(index=0, score=0.9198199510574341, display_name=None, category_name=None)], keypoints=[NormalizedKeypoint(x=0.5325621962547302, y=0.5273392796516418, label='', score=0.0), NormalizedKeypoint(x=0.6399016976356506, y=0.534194827079773, label='', score=0.0), NormalizedKeypoint(x=0.5969359278678894, y=0.6313751339912415, label='', score=0.0), NormalizedKeypoint(x=0.5905869603157043, y=0.7282310128211975, label='', score=0.0), NormalizedKeypoint(x=0.4512244164943695, y=0.5746437907218933, label='', score=0.0), NormalizedKeypoint(x=0.6818028092384338, y=0.5820711851119995, label='', score=0.0)])])


def print_result(result: FaceDetectorResult, output_image: mp.Image, timestamp_ms: int):
	global latest_result
	latest_result = result

def draw_keypoints(frame, detection_result):
	# Draw keypoints for each detected face
	if detection_result and detection_result.detections:
		h, w, _ = frame.shape
		for detection in detection_result.detections:
			if detection.keypoints:
				for kp in detection.keypoints:
					x = int(kp.x * w)
					y = int(kp.y * h)
					cv2.circle(frame, (x, y), 3, (0, 255, 0), -1)


def main():
	global frames_count
	options = FaceDetectorOptions(
		base_options=BaseOptions(model_asset_path='models/mediapipe/blaze_face_short_range.tflite'),
		running_mode=VisionRunningMode.LIVE_STREAM,
		result_callback=print_result)
	cap = cv2.VideoCapture(0)
	if not cap.isOpened():
		print("Error: Could not open webcam.")
		return
	with FaceDetector.create_from_options(options) as detector:
		while True:
			ret, frame = cap.read()
			if not ret:
				print("Error: Failed to read frame from webcam.")
				break

			frames_count += 1

			mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
			detector.detect_async(mp_image, frames_count)

			# Draw keypoints if available
			draw_keypoints(frame, latest_result)

			cv2.imshow('Webcam', frame)
			if cv2.waitKey(1) & 0xFF == ord('q'):
				break
		cap.release()
		cv2.destroyAllWindows()

if __name__ == "__main__":
	main()
