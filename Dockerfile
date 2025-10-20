FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy scrolls
COPY . .

# Install dependencies
RUN pip install flask

# Expose Flask port
EXPOSE 5000

# Shrine-safe entry chant
CMD ["python3", "app.py"]
