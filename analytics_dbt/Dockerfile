FROM python:3.10-slim

WORKDIR /usr/app/mfi_dbt_project

RUN pip install --no-cache-dir dbt-postgres pandas sqlalchemy psycopg2-binary

COPY . /usr/app/

CMD ["tail", "-f", "/dev/null"]
