FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y python3 iputils-ping net-tools && apt-get clean

WORKDIR /app
COPY . /app

EXPOSE 80

CMD ["sleep", "infinity"]
