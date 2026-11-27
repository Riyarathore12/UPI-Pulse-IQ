# UPI Pulse IQ — Day 13
PhonePe historical platform payment analytics, not all UPI transactions. Source: https://github.com/PhonePe/pulse (CDLA-Permissive-2.0). Run `pip install -r requirements.txt`, `python ingest.py`, `streamlit run app.py`. Data is fetched from the current repository; no fabricated values. Missing amount values are not estimated. Forecast uses chronological last-four-quarter holdout and a linear baseline. SQL lab includes 25 aggregation queries. Capture actual screenshots with `python -m playwright install chromium` then `python capture.py` while the server runs. No geographic boundary map or district/user/merchant analysis in this edition.


<!-- SCREENSHOTS START -->
## Dashboard Screenshots

### 1

![1](screenshots/1.png)

### 2

![2](screenshots/2.png)

### 3

![3](screenshots/3.png)

### 4

![4](screenshots/4.png)

### 5

![5](screenshots/5.png)

<!-- SCREENSHOTS END -->
