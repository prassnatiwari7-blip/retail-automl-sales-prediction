FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV FLASK_ENV=production

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p data/uploads instance models app/static/plots app/static/reports logs

EXPOSE 8000

CMD ["waitress-serve", "--host=0.0.0.0", "--port=8000", "wsgi:app"]
