FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1
WORKDIR /tests
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN useradd --create-home tester
USER tester
CMD ["pytest"]