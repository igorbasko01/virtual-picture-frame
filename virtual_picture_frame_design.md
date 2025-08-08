# Virtual Picture Frame: Design Document

## Overview
The Virtual Picture Frame is a Python application that uses a webcam to track the head and eye position of a single user in real time. By leveraging MediaPipe for face and eye tracking, the application dynamically rotates and moves a displayed picture to simulate a 3D frame that responds to the user's perspective. In the future, the system will be extended to control a Unity-based 3D world using the same tracking data.

## Goals
- Track a single user's head and eye position using a webcam.
- Rotate and move a displayed image in real time based on the user's viewpoint.
- Provide a modular architecture to allow future integration with Unity.

## Technology Stack
- **Language:** Python 3.x
- **Computer Vision:** MediaPipe (for face and eye tracking)
- **GUI/Display:** OpenCV (for image display and manipulation)
- **Future Integration:** Unity (C#) via network or IPC

## System Architecture

### Components
1. **Camera Input**
   - Captures video frames from the webcam.
2. **MediaPipe Face & Eye Tracking**
   - Detects face landmarks, head pose, and eye position.
   - Outputs normalized coordinates for head and eye orientation.
3. **Picture Renderer**
   - Loads and displays an image.
   - Applies affine or perspective transformations to simulate 3D rotation/movement based on tracking data.
4. **Unity Integration (Future)**
   - Sends head/eye tracking data to a Unity application for 3D world manipulation.

## Data Flow
1. Capture frame from webcam.
2. Process frame with MediaPipe to extract head and eye position.
3. Calculate transformation matrix for the image based on user position.
4. Render the transformed image in a window.
5. (Future) Send tracking data to Unity for 3D world manipulation.

## Key Algorithms
- **Head Pose Estimation:** Use MediaPipe face mesh landmarks to estimate 3D head orientation (yaw, pitch, roll).
- **Eye Tracking:** Use eye landmarks to estimate gaze direction.
- **Image Transformation:** Apply affine or perspective transform to the image to simulate 3D movement.

## User Interface
- Simple window displaying the picture.
- Real-time updates as the user moves their head/eyes.
- (Optional) Overlay for debugging: show detected landmarks and orientation vectors.

## Extensibility
- Modular design: tracking, rendering, and integration components are decoupled.
- Unity integration via socket, REST API, or shared memory.

## Future Work
- Unity 3D world that responds to head/eye tracking.
- Multi-user support.
- Improved gaze estimation and calibration.
- Support for different input devices (e.g., depth cameras).

## References
- [MediaPipe Face Detector](https://ai.google.dev/edge/mediapipe/solutions/vision/face_detector)
- [OpenCV Python Documentation](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html)
- [Unity Scripting API](https://docs.unity3d.com/ScriptReference/)

---
*Last updated: August 8, 2025*
