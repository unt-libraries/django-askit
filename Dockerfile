FROM python:3.14-slim
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app
WORKDIR /app
COPY pyproject.toml ./
COPY askit_config ./askit_config
COPY askit ./askit
COPY secrets.json ./
RUN pip install --upgrade pip
RUN pip install .[all]
RUN pip install gunicorn
COPY manage.py ./
RUN python manage.py migrate --noinput
RUN python manage.py collectstatic --noinput
EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "askit_config.wsgi:application"]
