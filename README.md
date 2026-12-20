# QuickMart

Backend for a quick-commerce app, the 10-minute-delivery kind: dark stores, a product catalog, per-store inventory, carts and orders.

I'm building it to get properly comfortable with the boring-but-important parts of a backend: schema design, migrations, auth and keeping data access in one place.

## Stack

- **API:** FastAPI, Pydantic v2
- **Database:** MySQL via SQLAlchemy 2.x (async) and PyMySQL
- **Migrations:** Alembic
- **Auth:** JWT (PyJWT) with bcrypt password hashing
- **Tooling:** uv, Python 3.14

## Structure

```
app/
  core/          config, database session, security helpers
  models/        users, addresses, stores, catalog, carts, orders
  schemas/       request and response models
  repositories/  all database access lives here
  services/      auth and store logic
alembic/         migrations, one per schema step
```

## Status

Work in progress.

- [x] Data model: users and addresses, dark stores, categories, products, inventory, carts, orders
- [x] Alembic migrations for each step
- [x] Auth service and repository layer
- [ ] API routes
- [ ] Nearest-store lookup and stock checks at checkout
- [ ] Tests

## Run locally

```bash
uv sync
cp .env.example .env      # set DATABASE_URL, JWT_SECRET_KEY, ACCESS_TOKEN_EXPIRE_MINUTES
uv run alembic upgrade head
```
