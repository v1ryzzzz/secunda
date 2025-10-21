FROM python:3.11-slim

WORKDIR /application

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

COPY requirements.txt /application/
RUN pip install -r requirements.txt

COPY . .

WORKDIR /application/src

COPY startup.sh /application/src/

RUN sed -i 's/\r$//' /application/src/startup.sh

RUN chmod +x /application/src/startup.sh

CMD ["sh", "-c", "sleep 10 && ./startup.sh"]

EXPOSE 8000