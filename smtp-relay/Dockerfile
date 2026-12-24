# Patched layer on top of the upstream boky/postfix image.
# Upgrades OS packages (apk) and, if pip exists in the image, the three Python
# packages Trivy flags. Everything else (entrypoint, config, behaviour) is inherited.
FROM docker.io/boky/postfix:latest-alpine
USER root
RUN apk upgrade --no-cache \
 && if command -v pip3 >/dev/null 2>&1; then \
      pip3 install --no-cache-dir --upgrade --break-system-packages msgpack setuptools urllib3; \
    fi
