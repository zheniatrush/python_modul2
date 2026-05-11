FROM python:3.11-slim

ENV TRUSH_SURNAME=Trush

WORKDIR /Trush
COPY 1_trush.py 11_trush.py ./

CMD ["python", "11_trush.py"]
