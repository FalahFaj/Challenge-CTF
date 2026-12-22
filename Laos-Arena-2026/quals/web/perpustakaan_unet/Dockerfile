FROM python:3.11-slim

WORKDIR /app

RUN useradd -m ctfuser

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV FLAG="LA26{Gak_semuanya_harus_lewat_form_input_kan}"

USER ctfuser

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "3", "app:app"]
