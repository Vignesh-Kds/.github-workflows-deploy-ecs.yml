FROM python:3.12-slim

WORKDIR /app

# Install Flask
RUN pip install flask

# Copy the application
COPY ./app.py /app/app.py

EXPOSE 5000

CMD ["python", "app.py"]
