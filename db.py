import psycopg2
from psycopg2.extras import RealDictCursor
from config import Config
from models.producto import ProductoCosmetico

def get_db_connection():
    try:
        return psycopg2.connect(
            host=Config.DB_HOST,
            port=Config.DB_PORT,
            dbname=Config.DB_NAME,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD
        )
        print("Conexión a la base de datos establecida correctamente.")
    except Exception as ex:
        print(f"Error al conectar a la base de datos: {ex}")
def obtener_productos_activos():
    """Obtiene productos no eliminados (deleted_at IS NULL) con su categoría."""
    conn = get_db_connection()
    productos = []
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                SELECT
                    p.producto_id, p.sku, p.producto_nombre, p.marca,
                    p.tono_presentacion, p.precio_compra, p.precio_venta,
                    p.stock_actual, p.stock_minimo, p.fecha_vencimiento,
                    c.categoria_nombre
                FROM producto p
                INNER JOIN categoria c ON p.categoria_id = c.categoria_id
                WHERE p.deleted_at IS NULL
                ORDER BY p.producto_id ASC;
            """)
            for row in cur.fetchall():
                productos.append(
                    ProductoCosmetico(
                        producto_id=row['producto_id'],
                        sku=row['sku'],
                        producto_nombre=row['producto_nombre'],
                        marca=row['marca'],
                        tono_presentacion=row['tono_presentacion'],
                        precio_compra=float(row['precio_compra']),
                        precio_venta=float(row['precio_venta']),
                        stock_actual=row['stock_actual'],
                        stock_minimo=row['stock_minimo'],
                        fecha_vencimiento=row['fecha_vencimiento'],
                        categoria_nombre=row['categoria_nombre']
                    )
                )
    finally:
        conn.close()
    return productos


def registrar_movimiento_sp(producto_id, usuario_id, tipo_movimiento, cantidad, motivo):
    """Ejecuta el procedimiento almacenado sp_registrar_movimiento mediante CALL."""
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "CALL sp_registrar_movimiento(%s, %s, %s, %s, %s);",
                (producto_id, usuario_id, tipo_movimiento, cantidad, motivo)
            )
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()


def obtener_productos_placeholder():
    """Datos simulados con la nueva estructura para pruebas sin conexión a BD."""
    return [
        ProductoCosmetico(1, "COS-LAB-001", "Labial Mate Velvet", "Maybelline", "Tono 02 Nude Rose", 22.00, 38.00, 40, 10, "2028-06-15", "Labios"),
        ProductoCosmetico(2, "COS-ROS-002", "Base Líquida HD Pro", "L'Oréal", "Tono 120 Natural (30 ml)", 42.00, 68.50, 25, 8, "2027-11-30", "Rostro"),
        ProductoCosmetico(3, "COS-OJO-003", "Paleta de Sombras Nude", "MAC", "12 Tonos Tierra", 95.00, 148.00, 6, 8, "2028-03-10", "Ojos"),
        ProductoCosmetico(4, "COS-OJO-004", "Máscara Lash Sensational", "Maybelline", "Negro Intenso (9.5 ml)", 26.00, 44.00, 4, 10, "2027-08-20", "Ojos"),
    ]

def obtener_categorias():
    conn = get_db_connection()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT categoria_id, categoria_nombre FROM categoria WHERE deleted_at IS NULL ORDER BY categoria_nombre;")
            return cur.fetchall()
    finally:
        if conn:
            conn.close()


def obtener_proveedores():
    conn = get_db_connection()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT proveedor_id, proveedor_nombre FROM proveedor WHERE deleted_at IS NULL ORDER BY proveedor_nombre;")
            return cur.fetchall()
    finally:
        if conn:
            conn.close()


def insertar_producto_sp(datos):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """CALL sp_registrar_producto(
                    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
                );""",
                datos
            )
        conn.commit()
    except Exception as e:
        if conn:
            conn.rollback()
        raise e
    finally:
        if conn:
            conn.close()


def eliminar_producto_logico(producto_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("UPDATE producto SET deleted_at = NOW() WHERE producto_id = %s;", (producto_id,))
        conn.commit()
    except Exception as e:
        if conn:
            conn.rollback()
        raise e
    finally:
        if conn:
            conn.close()