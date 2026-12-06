# ASL Webcam Detector

A Windows desktop app for practicing 24 static American Sign Language (ASL) letters. It draws a box around the hand and displays the predicted letter and confidence score. J and Z are excluded because they use movement.

## Run the app on Windows

Tested with Python 3.14.3, an Intel Core Ultra 5 125H CPU, and a built-in webcam. Open PowerShell in the project folder and install the dependencies:

~~~powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
~~~

Confirm that the trained model is at `models/best.pt`, then start the app:

~~~powershell
.\.venv\Scripts\python.exe .\app.py
~~~

Keep the app at its normal window size and hold a sign steady with your whole hand visible. Press **Q** in the app window to quit. If the camera fails to open, close other apps using it and try again.

## Dataset and training

We used the [American Sign Language Letters dataset, Roboflow export v1](https://universe.roboflow.com/duyguj/american-sign-language-letters-vouo0/dataset/1), provided by David Lee and listed as public domain. The dataset preparation script reads the YOLOv8 export from `dataset_raw`, excludes images labeled J or Z, and saves the 24-class dataset to `dataset_static`.

We fine-tuned [Ultralytics YOLOv8n](https://docs.ultralytics.com/models/yolov8/) on 900 training images for 30 epochs on a CPU, using an image size of 320 and a batch size of 8. See the [Ultralytics license page](https://www.ultralytics.com/license) for the upstream licensing terms.

## Results

| Split | Images | Precision | Recall | mAP50 | mAP50-95 |
|---|---:|---:|---:|---:|---:|
| Validation | 129 | 0.941 | 0.903 | 0.965 | 0.901 |
| Held-out test | 61 | 0.750 | 0.890 | 0.929 | 0.881 |

The held-out test covers 22 letters. E and L were included in a separate webcam check with one signer and two setups. The webcam check produced 8 clear matches in 12 trials, and one trial switched between E and S.
