from databse import get_connection
import sqlite3
# ========= GASTOS ===========
def agregar_gasto(descripcion, monto, categoria):
    connection = get_connection()
    cursor =connection.cursor()
    cursor.execute("""
        INSERT INTO gastos (descripcion, monto, categoria)
        VALUES (? , ?, ?)
    """, (descripcion, monto, categoria))
    
    connection.commit()
    connection.close()

def obtener_gastos():
    connection = get_connection()
    cursor = connection.cursor()
    
    cursor.execute ("SELECT id, descripcion, monto, categoria, fecha FROM gastos ORDER BY fecha DESC")
    gastos = cursor.fetchall()
    
    connection.close()
    return gastos

def eliminar_gasto(gasto_id):
    connection = get_connection()
    cursor = connection.cursor()
    
    cursor.execute(" DELETE FROM gastos WHERE id = ?", (gasto_id,))
    
    connection.commit()
    connection.close()

# =========== INGRESOS ============
def agregar_ingresos(descripcion, monto, categoria):
    conn=sqlite3.connect("gastos.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO ingresos (descripcion, monto, categoria)
        VALUES (?,?,?)
    """, (descripcion, monto, categoria))
    conn.commit()
    conn.close()
    

def obtener_ingresos():
    conn=sqlite3.connect("gastos.db")
    cursor =conn.cursor()
    cursor.execute("SELECT * FROM ingresos")
    ingresos= cursor.fetchall()
    conn.close()
    return ingresos

def eliminar_ingresos(ingreso_id):
    conn =sqlite3.connect("gastos.db")
    cursor=conn.cursor()
    cursor.execute("DELETE FROM ingresos WHERE id = ?", (ingreso_id,))
    conn.commit()
    conn.close()
    
