from fastapi import FastAPI
from database import SessionLocal
from sqlalchemy import text

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Bot funcionando correctamente"}

@app.get("/test-db")
def test_db():
    db = SessionLocal()
    try:
        db.execute(text("""
            INSERT INTO reservas (telefono, nombre_cliente, fecha, sabor, tamano)
            VALUES ('51999999999', 'Prueba Cliente', '2026-03-20', 'Chocolate', 'Grande')
        """))
        db.commit()
        return {"status": "Reserva insertada correctamente"}
    except Exception as e:
        return {"error": str(e)}
    finally:
        db.close()

@app.get("/verificar-fecha/{fecha}")
def verificar_fecha(fecha: str):
    db = SessionLocal()
    try:
        resultado = db.execute(text("""
            SELECT COUNT(*) FROM reservas WHERE fecha = :fecha
        """), {"fecha": fecha}).fetchone()

        cantidad = resultado[0]

        if cantidad >= 10:
            return {"disponible": False, "mensaje": "Día lleno"}
        else:
            return {"disponible": True, "reservas_actuales": cantidad}
    except Exception as e:
        return {"error": str(e)}
    finally:
        db.close()