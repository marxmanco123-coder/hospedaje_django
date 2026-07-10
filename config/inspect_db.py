import sqlite3
import os
path = os.path.join(os.getcwd(), 'db.sqlite3')
print('DB', path)
conn = sqlite3.connect(path)
c = conn.cursor()
print('\nHABITACIONES:')
for row in c.execute('SELECT id, numero, tipo_id, precio, disponible, descripcion FROM hospedaje_habitacion'):
    print(row)
print('\nTIPOS:')
for row in c.execute('SELECT id, nombre, descripcion FROM hospedaje_tipohabitacion'):
    print(row)
conn.close()
