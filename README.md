\# ASL Webcam Detector



This desktop app helps beginners practice static American Sign Language (ASL) handshapes. It uses a webcam to locate the hand and display the predicted letter and confidence score. It supports 24 letters. J and Z are outside the scope because they use movement.



\## Run the app on Windows



The app was tested with Python 3.14.3 on Windows using a CPU and a built-in webcam.



1\. Open PowerShell in the project folder.

2\. Create a virtual environment and install the dependencies:



&#x20;  ```powershell

&#x20;  py -3.14 -m venv .venv

&#x20;  .\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt

&#x20;  ```



3\. Make sure the trained model file is at `models\\best.pt`.

4\. Start the app:



&#x20;  ```powershell

&#x20;  .\\.venv\\Scripts\\python.exe .\\app.py

&#x20;  ```



Keep the app at its normal window size for the demo. Hold a sign steady with your whole hand visible. Press \*\*Q\*\* in the app window to quit. If the camera fails to open, close other apps that may be using it and try again.



\## Dataset and training



We used the \[American Sign Language Letters dataset, Roboflow export v1](https://universe.roboflow.com/duyguj/american-sign-language-letters-vouo0/dataset/1), provided by David Lee and listed as public domain. `prepare\_dataset.py` reads the YOLOv8 export from `dataset\_raw`, excludes images labeled J or Z, and writes the remapped 24-class dataset to `dataset\_static`.



We fine-tuned the \[Ultralytics YOLOv8n model](https://docs.ultralytics.com/models/yolov8/) for 30 epochs on a CPU using an image size of 320 and a batch size of 8. See the \[Ultralytics license page](https://www.ultralytics.com/license) for upstream licensing terms.



\## Results



| Split | Images | Precision | Recall | mAP50 | mAP50–95 |

|---|---:|---:|---:|---:|---:|

| Validation | 129 | 0.941 | 0.903 | 0.965 | 0.901 |

| Held-out test | 61 | 0.750 | 0.890 | 0.929 | 0.881 |



The test split covers 22 letters. E and L were evaluated separately in webcam trials. In a small webcam check with one signer and two setups, the app produced 8 clear matches in 12 trials. One trial switched between E and S.

