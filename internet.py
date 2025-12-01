from datetime import datetime
from db import conectar_db
from config import PRECIO_POR_HORA_INTERNET
from tabulate import tabulate

def iniciar_sesion(estacion):
    """Inicia una sesión de internet."""
    if not estacion or not estacion.strip():
        print("✗ Error: El nombre de la estación no puede estar vacío.")
        return None
    
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        inicio = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('INSERT INTO sesiones_internet (estacion, inicio) VALUES (?, ?)', 
                      (estacion.strip(), inicio))
        sesion_id = cursor.lastrowid
        conn.commit()
        print(f"✓ Sesión iniciada en '{estacion}'. ID: {sesion_id}")
        print(f"   Hora de inicio: {inicio}")
        return sesion_id
    except Exception as e:
        print(f"✗ Error al iniciar sesión: {e}")
        return None
    finally:
        conn.close()

def finalizar_sesion(sesion_id, precio_por_hora=None):
    """Finaliza sesión y calcula costo."""
    if precio_por_hora is None:
        precio_por_hora = PRECIO_POR_HORA_INTERNET
    
    conn = conectar_db()
    cursor = conn.cursor()
    
    try:
        fin = datetime.now()
        cursor.execute('SELECT estacion, inicio, fin FROM sesiones_internet WHERE id = ?', (sesion_id,))
        result = cursor.fetchone()
        
        if not result:
            print(f"✗ Error: No se encontró la sesión con ID {sesion_id}.")
            return None
        
        estacion, inicio_str, existing_fin = result
        
        if existing_fin:
            print(f"✗ Error: La sesión ya fue finalizada el {existing_fin}.")
            return None
        
        inicio = datetime.strptime(inicio_str, '%Y-%m-%d %H:%M:%S')
        duracion = fin - inicio
        
        # Calcular duración en formato legible
        horas = duracion.total_seconds() / 3600
        minutos = (duracion.total_seconds() % 3600) / 60
        
        costo = round(horas * precio_por_hora, 2)
        
        cursor.execute('UPDATE sesiones_internet SET fin = ?, costo = ? WHERE id = ?', 
                      (fin.strftime('%Y-%m-%d %H:%M:%S'), costo, sesion_id))
        conn.commit()
        
        print("\n" + "="*60)
        print("✓ SESIÓN FINALIZADA")
        print("="*60)
        print(f"Estación: {estacion}")
        print(f"Inicio: {inicio_str}")
        print(f"Fin: {fin.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Duración: {int(horas)} horas y {int(minutos)} minutos")
        print(f"Costo: ${costo:.2f}")
        print("="*60)
        
        return costo
    except Exception as e:
        print(f"✗ Error al finalizar sesión: {e}")
        return None
    finally:
        conn.close()

def ver_sesiones_activas():
    """Muestra todas las sesiones de internet activas."""
    conn = conectar_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute('SELECT id, estacion, inicio FROM sesiones_internet WHERE fin IS NULL ORDER BY inicio DESC')
        sesiones = cursor.fetchall()
        
        if sesiones:
            print("\n" + "="*60)
            print("🌐 SESIONES DE INTERNET ACTIVAS")
            print("="*60)
            print(tabulate(sesiones, headers=['ID', 'Estación', 'Hora Inicio'], tablefmt='grid'))
            print(f"\nTotal de sesiones activas: {len(sesiones)}")
        else:
            print("\nNo hay sesiones de internet activas en este momento.")
    except Exception as e:
        print(f"✗ Error al consultar sesiones: {e}")
    finally:
        conn.close()