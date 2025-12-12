# this is the main file of the project.
# it:
# - opens the webcam
# - detects objects using detector.py
# - draws ar overlays using overlay.py
# - handles mouse clicks to show an info card
# - uses activity.py for movement and context activity

import cv2
from detector import detect_objects
from overlay import draw_detection, draw_info_card
from activity import classify_activity, infer_context_activity

# global variables used across functions
current_detections = []        # detections in the current frame
selected_detection = None      # detection that the user clicked on
prev_person_detection = None   # last person detection for movement activity


def mouse_callback(event, x, y, flags, param):
    """
    mouse callback function.

    called automatically whenever the user interacts
    with the window.

    here we check for left mouse button clicks.
    if the user clicks inside a detection box, we save
    that detection as selected_detection.
    """
    global selected_detection, current_detections

    if event == cv2.EVENT_LBUTTONDOWN:
        # loop through all detections and see which one was clicked
        for det in current_detections:
            if det["x1"] <= x <= det["x2"] and det["y1"] <= y <= det["y2"]:
                selected_detection = det
                break


def main():
    """
    main program loop:
    - open camera
    - read frames
    - detect objects
    - infer activity (movement + context)
    - draw ar overlays and info card
    - quit when user presses esc
    """
    global current_detections, selected_detection, prev_person_detection

    # open the webcam (0 = default camera, cap_avfoundation for macos)
    cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

    # check camera
    if not cap.isOpened():
        print("could not open camera. please check your webcam or permissions.")
        return

    # name of the window
    window_name = "yolov8 ar detection"

    # create window and set mouse callback
    cv2.namedWindow(window_name)
    cv2.setMouseCallback(window_name, mouse_callback)

    # main loop
    while True:
        # read one frame
        ret, frame = cap.read()
        if not ret:
            break

        # detect objects in this frame
        current_detections = detect_objects(frame)

        # infer context-based activity from all detections
        context_activity = infer_context_activity(current_detections)

        # find the first person detection, if any
        person_det = None
        for det in current_detections:
            if det["label"] == "person":
                person_det = det
                break

        # if we have a person, compute movement and full activity string
        if person_det is not None:
            movement = classify_activity(prev_person_detection, person_det)

            # combine context and movement, for example:
            # "reading, still" or "working, moving"
            if context_activity == "no person detected":
                # should not happen if we have person, but just in case
                full_activity = movement
            else:
                full_activity = f"{context_activity}, {movement}"

            # store inside the detection dictionary
            person_det["activity"] = full_activity

            # save person detection for next frame
            prev_person_detection = person_det
        else:
            # no person this frame
            prev_person_detection = None

        # draw all detections with ar overlays
        for det in current_detections:
            draw_detection(frame, det)

        # draw info card if user has selected something
        draw_info_card(frame, selected_detection)

        # show the final frame
        cv2.imshow(window_name, frame)

        # esc key to exit (key code 27)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    # clean up
    cap.release()
    cv2.destroyAllWindows()


# standard python pattern: run main() only if this file is executed directly
if __name__ == "__main__":
    main()
