# Patched layer on top of the upstream Redis image that Argo CD uses.
# Upgrades the Alpine OS packages (busybox, OpenSSL ...). Redis and its entrypoint are
# inherited unchanged, and the image goes back to the user it ran as before.
FROM public.ecr.aws/docker/library/redis:8.12.2-alpine
ARG ORIG_USER=root
USER root
RUN apk upgrade --no-cache
USER ${ORIG_USER}
