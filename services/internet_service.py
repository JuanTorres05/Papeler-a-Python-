from datetime import datetime
from db import conectar_db
from config import PRECIO_POR_HORA_INTERNET

def iniciar_sesion(estacion):
    """Inicia una sesión de internet."""
    if not estacion or not estacion.strip():
        raise ValueError("El nombre de la estación no puede estar vacío.")
    
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        inicio = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('INSERT INTO sesiones_internet (estacion, inicio) VALUES (?, ?)', 
                      (estacion.strip(), inicio))
        sesion_id = cursor.lastrowid
        conn.commit()
        return {'id': sesion_id, 'estacion': estacion, 'inicio': inicio}
    except Exception as e:
        raise Exception(f"Error al iniciar sesión: {e}")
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
            raise ValueError(f"No se encontró la sesión con ID {sesion_id}.")
        
        estacion, inicio_str, existing_fin = result
        
        if existing_fin:
            raise ValueError(f"La sesión ya fue finalizada el {existing_fin}.")
        
        inicio = datetime.strptime(inicio_str, '%Y-%m-%d %H:%M:%S')
        duracion = fin - inicio
        
        # Calcular duración en formato legible
        horas = duracion.total_seconds() / 3600
        
        costo = round(horas * precio_por_hora, 2)
        fin_str = fin.strftime('%Y-%m-%d %H:%M:%S')
        
        cursor.execute('UPDATE sesiones_internet SET fin = ?, costo = ? WHERE id = ?', 
                      (fin_str, costo, sesion_id))
        conn.commit()
        
        return {
            'estacion': estacion,
            'inicio': inicio_str,
            'fin': fin_str,
            'duracion_segundos': duracion.total_seconds(),
            'costo': costo
        }
    except Exception as e:
        raise e
    finally:
        conn.close()

def obtener_sesiones_activas():
    """Obtiene todas las sesiones de internet activas."""
    conn = conectar_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute('SELECT id, estacion, inicio FROM sesiones_internet WHERE fin IS NULL ORDER BY inicio DESC')
        sesiones = cursor.fetchall()
        return sesiones
    except Exception as e:
        raise Exception(f"Error al consultar sesiones: {e}")
    finally:
        conn.close()

def obtener_historial_sesiones(limit=50):
    """Obtiene el historial de sesiones finalizadas."""
    conn = conectar_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute('SELECT id, estacion, inicio, fin, costo FROM sesiones_internet WHERE fin IS NOT NULL ORDER BY fin DESC LIMIT ?', (limit,))
        sesiones = cursor.fetchall()
        return sesiones
    except Exception as e:
        raise Exception(f"Error al consultar historial: {e}")
    finally:
        conn.close()
