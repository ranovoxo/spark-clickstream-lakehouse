FROM bitnami/spark:3.5.1

# Switch to root to install extra packages
USER root

# Install Python deps
RUN apt-get update && apt-get install -y python3-pip && rm -rf /var/lib/apt/lists/*
COPY requirements.txt /tmp/requirements.txt
RUN pip3 install -r /tmp/requirements.txt

# Set working directory inside container
WORKDIR /app

# Default command
CMD [ "bash" ]
