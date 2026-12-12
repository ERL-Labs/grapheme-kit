# Backend image for the grapheme-kit demo.
#
# Build from the repository root:
#     docker build -f demo/backend/Dockerfile -t grapheme-kit-demo-api .
#
# The library is installed from PyPI (latest release by default), so the demo
# always runs the published package. Pin a version with:
#     docker build --build-arg GRAPHEME_KIT_VERSION=0.2.0 ...
#
# Portable across hosts: the server binds to $PORT (default 7860, which is what
# Hugging Face Spaces expects). On Koyeb / your own box, $PORT is injected.
FROM python:3.14-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONUTF8=1 \
    PIP_NO_CACHE_DIR=1 \
    PORT=7860

WORKDIR /app

# 1) Install the library (and its scientific deps) from PyPI.
#    Fetching the PyPI metadata invalidates the build cache whenever a new
#    release is published, so a rebuild never reuses an older install.
ARG GRAPHEME_KIT_VERSION=
ADD https://pypi.org/pypi/grapheme-kit/json /tmp/grapheme-kit-pypi.json
RUN pip install --upgrade pip \
 && pip install "grapheme-kit${GRAPHEME_KIT_VERSION:+==$GRAPHEME_KIT_VERSION}" \
 && rm /tmp/grapheme-kit-pypi.json

# 2) Install the web layer.
COPY demo/backend/requirements.txt ./demo-requirements.txt
RUN pip install -r demo-requirements.txt

# 3) Copy the API code.
COPY demo/backend/app ./app

EXPOSE 7860
# Shell form so ${PORT} is expanded at runtime.
CMD uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-7860}
