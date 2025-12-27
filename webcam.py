import cv2
import time

CAM_INDEX = 0      # change to 1,2... if you have multiple cameras
OUT_FILENAME = "output.mp4"
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
FPS = 20.0

def main():
    cap = cv2.VideoCapture(CAM_INDEX, cv2.CAP_DSHOW)  # Windows: cv2.CAP_DSHOW may be helpful
    if not cap.isOpened():
        print("ERROR: Cannot open camera index", CAM_INDEX)
        return

    # Try to set resolution
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')  # or 'XVID'
    out = None
    recording = False

    print("Controls:  q = quit,  s = save frame,  r = start/stop recording,")
    print("          b/B = lower/raise brightness (if supported),  e/E = lower/raise exposure (if supported)")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("WARNING: Frame not received")
            break

        cv2.imshow("Webcam", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            fname = f"capture_{int(time.time())}.png"
            cv2.imwrite(fname, frame)
            print("Saved", fname)
        elif key == ord('r'):
            recording = not recording
            if recording:
                print("Start recording")
                out = cv2.VideoWriter(OUT_FILENAME, fourcc, FPS,
                                      (int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
                                       int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))))
            else:
                print("Stop recording")
                if out:
                    out.release()
                    out = None
        elif key == ord('b'):   # lower brightness
            cur = cap.get(cv2.CAP_PROP_BRIGHTNESS)
            cap.set(cv2.CAP_PROP_BRIGHTNESS, max(0, cur - 0.05))
            print("Brightness ->", cap.get(cv2.CAP_PROP_BRIGHTNESS))
        elif key == ord('B'):   # raise brightness
            cur = cap.get(cv2.CAP_PROP_BRIGHTNESS)
            cap.set(cv2.CAP_PROP_BRIGHTNESS, min(1, cur + 0.05))
            print("Brightness ->", cap.get(cv2.CAP_PROP_BRIGHTNESS))
        elif key == ord('e'):   # lower exposure (value meaning varies by driver)
            cur = cap.get(cv2.CAP_PROP_EXPOSURE)
            cap.set(cv2.CAP_PROP_EXPOSURE, cur - 1)
            print("Exposure ->", cap.get(cv2.CAP_PROP_EXPOSURE))
        elif key == ord('E'):
            cur = cap.get(cv2.CAP_PROP_EXPOSURE)
            cap.set(cv2.CAP_PROP_EXPOSURE, cur + 1)
            print("Exposure ->", cap.get(cv2.CAP_PROP_EXPOSURE))

        if recording and out is not None:
            out.write(frame)

    if out: out.release()
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
