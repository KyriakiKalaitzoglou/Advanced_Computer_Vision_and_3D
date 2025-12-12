# this file contains drawing functions for the ar overlays.
# it draws:
# - bounding boxes around detected objects
# - ar-style panels above each object
# - a side info card when the user clicks on an object
# it also shows activity information for the person.

import cv2

# short text descriptions for the info card
descriptions = {
    "person": "person object for activity.",
    "bottle": "bottle used for liquids.",
    "laptop": "portable computer device.",
    "cup": "drinking cup or mug.",
    "book": "reading material."
}


def draw_detection(frame, det):
    """
    draw one detection (one object) on the frame.

    frame: image from the webcam
    det:   dictionary with:
           x1, y1, x2, y2, label, conf, color, [activity]
    """
    # read values from the detection
    x1 = det["x1"]
    y1 = det["y1"]
    x2 = det["x2"]
    y2 = det["y2"]
    label = det["label"]
    conf = det["conf"]
    color = det["color"]

    # get activity if present. for non-person objects this may be empty
    activity = det.get("activity", "")

    # draw main bounding box
    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

    # adjust panel height if we want to show activity
    if label == "person" and activity:
        panel_height = 55
    else:
        panel_height = 40

    # keep panel inside the image
    panel_top = max(y1 - panel_height, 0)
    panel_bottom = y1

    # draw filled panel
    cv2.rectangle(frame, (x1, panel_top), (x2, panel_bottom), color, -1)

    # text lines
    text_object = f"object: {label}"
    text_conf = f"conf: {conf:.2f}"

    text_x = x1 + 5
    text_y = panel_top + 15

    # object line
    cv2.putText(
        frame,
        text_object,
        (text_x, text_y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0, 0, 0),
        1,
    )

    # confidence line
    cv2.putText(
        frame,
        text_conf,
        (text_x, text_y + 15),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0, 0, 0),
        1,
    )

    # activity line (only for person)
    if label == "person" and activity:
        cv2.putText(
            frame,
            f"activity: {activity}",
            (text_x, text_y + 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 0, 0),
            1,
        )


def draw_info_card(frame, det):
    """
    draw a side info card for the selected detection.

    this is called from main.py when the user has clicked
    on an object. if det is None, nothing is drawn.
    """
    if det is None:
        return

    # get width and height of the frame
    h, w, _ = frame.shape

    # card size and position (top right corner)
    card_width = 260
    card_height = 130
    margin = 10

    x1 = w - card_width - margin
    y1 = margin
    x2 = w - margin
    y2 = margin + card_height

    # read detection values
    color = det["color"]
    label = det["label"]
    conf = det["conf"]
    desc = descriptions.get(label, "no description available.")
    activity = det.get("activity", "")

    # draw background
    cv2.rectangle(frame, (x1, y1), (x2, y2), color, -1)

    # draw border
    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 0), 2)

    # base text position
    text_x = x1 + 10
    text_y = y1 + 25

    # selected object line
    cv2.putText(
        frame,
        f"selected: {label}",
        (text_x, text_y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 0, 0),
        2,
    )

    # confidence line
    cv2.putText(
        frame,
        f"confidence: {conf:.2f}",
        (text_x, text_y + 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0, 0, 0),
        1,
    )

    # activity line for person
    if label == "person" and activity:
        cv2.putText(
            frame,
            f"activity: {activity}",
            (text_x, text_y + 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 0, 0),
            1,
        )
        desc_y = text_y + 60
    else:
        desc_y = text_y + 40

    # description line
    cv2.putText(
        frame,
        desc,
        (text_x, desc_y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.45,
        (0, 0, 0),
        1,
    )
