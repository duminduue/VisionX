"""VisionX application entry point."""

from app.vision.camera import Camera


def main() -> None:
    """Start the VisionX computer vision camera feed."""
    print("VisionX — Computer Vision Foundation")
    camera = Camera(camera_index=0, width=1280, height=720)
    camera.run()


if __name__ == "__main__":
    main()
