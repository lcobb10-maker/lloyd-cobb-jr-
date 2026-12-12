FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends openscad xvfb xauth python3 ca-certificates && rm -rf /var/lib/apt/lists/*
ENV QT_QPA_PLATFORM=offscreen
WORKDIR /work
USER 65534:65534
ENTRYPOINT ["openscad"]
