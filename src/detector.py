# this file handles object detection using yolo.
# it loads the pre-trained model and defines a function
# that runs detection on a frame and returns a list of detections.

from ultralytics import YOLO

# load the pre-trained yolo model (nano version)
# this model is trained on the coco dataset (80 object classes)
model = YOLO("yolov8n.pt")

# objects we care about for this project
target_classes = {"person", "bottle", "laptop", "cup", "book"}

# colors for each class (in b, g, r format)
colors = {
    "person": (0, 255, 0),      # green
    "bottle": (255, 0, 0),      # blue
    "laptop": (0, 165, 255),    # orange
    "cup": (255, 0, 255),       # pink
    "book": (0, 255, 255)       # yellow
}

# minimum confidence threshold for detections
confidence_threshold = 0.5

#here is where the detection happens
def detect_objects(frame):
    """
    run yolo on the frame and return a list of detections.

    input:
        frame: image from the webcam (numpy array)

    output:
        list of dictionaries, each with:
        {
            "x1": left,
            "y1": top,
            "x2": right,
            "y2": bottom,
            "label": class name (string),
            "conf": confidence (float),
            "color": (b, g, r) tuple
        }
    """
    detections = []

    # run the model on this frame
    results = model(frame, verbose=False)

    for r in results:
        for box in r.boxes:
            # box coordinates
            x1, y1, x2, y2 = box.xyxy[0].int().tolist()

            # class id and confidence
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])

            # skip low-confidence detections
            if conf < confidence_threshold:
                continue

            # map class id to label name
            label = model.names[cls_id]

            # keep only our chosen classes
            if label not in target_classes:
                continue

            # pick color for this label
            color = colors.get(label, (0, 255, 0))

            # save detection as a dictionary
            detections.append(
                {
                    "x1": x1,
                    "y1": y1,
                    "x2": x2,
                    "y2": y2,
                    "label": label,
                    "conf": conf,
                    "color": color,
                }
            )

    return detections
