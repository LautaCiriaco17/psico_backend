# Psicólogos API (FastAPI + SQLite + SQLModel)

Backend listo para producción (simple) para cargar y consultar profesionales.

## Endpoints principales

- `GET /health` — status
- `GET /professionals` — lista con filtros y paginación (`search`, `specialty`, `city`, `page`, `page_size`)
- `POST /professionals` — crear
- `GET /professionals/{id}` — detalle
- `PUT /professionals/{id}` — actualizar
- `DELETE /professionals/{id}` — borrar
- `POST /import/csv` — importar desde CSV (mismo formato que `profesionales_template.csv`)

## Ejecutar (dev)
```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

## Gunicorn (prod)
```bash
. .venv/bin/activate
gunicorn app.main:app --workers 3 --worker-class uvicorn.workers.UvicornWorker --bind 127.0.0.1:8001 --timeout 120
```

## CSV esperado
Cabeceras mínimas (no sensible a mayúsculas/minúsculas):
- name, license, specialties, phone, email, city, neighborhood, address, modalities, price, bio, rating, is_active
