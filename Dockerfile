# ---- Stage 1: build the wheel (build tools stay in this stage only) ----
FROM python:3.12-slim AS build
WORKDIR /src
COPY pyproject.toml README.md LICENSE ./
COPY src ./src
RUN pip install --no-cache-dir build && python -m build --wheel

# ---- Stage 2: small runtime image with just the installed package ----
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
COPY --from=build /src/dist/*.whl /tmp/
RUN pip install --no-cache-dir /tmp/*.whl && rm /tmp/*.whl
# Don't run as root inside the container
USER nobody
ENTRYPOINT ["tinycalc"]
CMD ["--help"]
