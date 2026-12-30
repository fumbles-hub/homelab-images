# Patched layer on top of the upstream Dex image that Argo CD uses.
# Upgrades the Alpine OS packages (OpenSSL, musl, busybox ...). The Dex program and its
# entrypoint are inherited unchanged, and the image goes back to the user it ran as before.
FROM ghcr.io/dexidp/dex:v2.46.1
ARG ORIG_USER=root
USER root
RUN apk upgrade --no-cache
USER ${ORIG_USER}
