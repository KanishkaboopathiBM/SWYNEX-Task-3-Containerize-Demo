
FROM python:3.12-slim

WORKDIR /app

# Create a non-root user
RUN useradd --create-home appuser

# Copy application code
COPY src/validate_data.py ./src/validate_data.py

# Copy input data
COPY input/ ./input/

# Create output folder and assign permissions
RUN mkdir -p /app/output && \
    chown -R appuser:appuser /app

# Switch to non-root user
USER appuser

# Environment configuration
ENV INPUT_FILE=/app/input/practice-data.csv
ENV OUTPUT_FILE=/app/output/validated-data.csv

# Run application
CMD ["python", "src/validate_data.py"]
