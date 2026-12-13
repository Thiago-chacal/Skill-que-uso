FROM python:3.12-slim
WORKDIR /app
COPY server.py .
ENV HOST=0.0.0.0 SKILLS_DIR=/data/custom-skills
EXPOSE 8766
CMD ["python3", "server.py", "--http"]
