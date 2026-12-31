# 1. Start from an official, small Python 3.12 image
FROM python:3.12-slim

# 2. Work inside a folder called /code in the container
WORKDIR /code

# 3. Install libraries first (this step gets cached between builds)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the app code and the sample trials
COPY app/ app/

# 5. Start the server. Cloud Run tells us which port to use via $PORT
CMD exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-7860}