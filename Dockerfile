FROM python:3.13-alpine
ARG REVISION
LABEL org.opencontainers.image.revision=$REVISION
ENV PYTHONUNBUFFERED=1
COPY *.py /app/
WORKDIR /app
CMD ["python", "main.py"]
