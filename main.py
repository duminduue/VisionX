"""VisionX application entry point."""

from app.vision.camera import Camera


def main() -> None:
    """Start the VisionX computer vision camera feed."""
    print("VisionX — Computer Vision Foundation")
    # Available presets: "720p", "480p", "360p"
    camera = Camera.from_resolution(resolution="720p", camera_index=0)
    camera.run()


if __name__ == "__main__":
    main()
