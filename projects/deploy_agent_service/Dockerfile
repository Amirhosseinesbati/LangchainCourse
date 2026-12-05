FROM python:3.12-slim
WORKDIR /app
COPY environments/m19/service.lock.txt /app/service.lock.txt
RUN python -m pip install --no-cache-dir --require-hashes -r service.lock.txt \
    && install -d -o 10001 -g 10001 /data
COPY projects/deploy_agent_service /app/projects/deploy_agent_service
USER 10001:10001
ENV COURSE_DB=/data/jobs.sqlite
EXPOSE 8000
HEALTHCHECK --interval=10s --timeout=2s --start-period=10s CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/healthz',timeout=1).close()"]
CMD ["uvicorn", "projects.deploy_agent_service.api:app_factory", "--factory", "--host", "0.0.0.0", "--port", "8000"]
