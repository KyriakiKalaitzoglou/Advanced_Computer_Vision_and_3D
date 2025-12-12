# this file contains simple activity detection logic.
# there are two types of activity here:
# 1) movement-based (moving / still) for the person
# 2) context-based (reading / working / drinking / standing)
#    based on which objects are present in the scene


def classify_activity(prev_det, current_det):
    """
    movement-based activity classification for a person.

    prev_det: detection dictionary from the previous frame
    current_det: detection dictionary from the current frame

    returns:
        "moving"  - if the person moved a lot between frames
        "still"   - if the person moved only a little
        "unknown" - if we do not have a previous detection
    """
    # if we do not have both detections, we cannot compare
    if prev_det is None or current_det is None:
        return "unknown"

    # get previous box coordinates
    prev_x1 = prev_det["x1"]
    prev_y1 = prev_det["y1"]
    prev_x2 = prev_det["x2"]
    prev_y2 = prev_det["y2"]

    # center of previous box
    prev_cx = (prev_x1 + prev_x2) / 2.0
    prev_cy = (prev_y1 + prev_y2) / 2.0

    # get current box coordinates
    cur_x1 = current_det["x1"]
    cur_y1 = current_det["y1"]
    cur_x2 = current_det["x2"]
    cur_y2 = current_det["y2"]

    # center of current box
    cur_cx = (cur_x1 + cur_x2) / 2.0
    cur_cy = (cur_y1 + cur_y2) / 2.0

    # movement in x and y
    dx = cur_cx - prev_cx
    dy = cur_cy - prev_cy

    # distance squared (no need for sqrt)
    dist_sq = dx * dx + dy * dy

    # threshold: about 20 pixels movement
    if dist_sq > 400:  # 20 * 20
        return "moving"
    else:
        return "still"


def infer_context_activity(detections):
    """
    infer a simple context-based activity from all detections.

    input:
        detections: list of detection dictionaries for this frame

    output:
        string such as:
            "reading", "working", "drinking", "standing",
            or "no person detected"
    """
    # collect all labels present in this frame
    labels = [d["label"] for d in detections]

    # if there is no person, we cannot assign a person activity
    if "person" not in labels:
        return "no person detected"

    # check combinations: these are simple rules
    if "book" in labels:
        return "reading"
    elif "laptop" in labels:
        return "working"
    elif "cup" in labels or "bottle" in labels:
        return "drinking"
    else:
        # default if only person (and maybe other objects we ignore)
        return "standing"
