# Fashion crush pop - Sistema de Gestión de Inventario

(el proyecto actualmente se pueden crear, actualizar y borrar productos, lo de la creacion de usuarios y los roles aun no se ha desarrollado, para ingresar a la sesion los datos estan en el config.py)
## 1. Restaurar la Base de Datos (PostgreSQL)
1. Crear una base de datos vacía llamada `postgress`(asi bien generico le puse a la base de datos) en pgAdmin 4 o `psql`.
2. Abrir el **Query Tool** sobre `postgress`, cargar el archivo `fashion crush pop.sql` y ejecutarlo (F5).
   *(Alternativa por terminal: `psql -U postgres -d inventario_cosmeticos -f backup_inventario.sql`)*

## 2. Configurar y Ejecutar el Proyecto (Python / Flask)
1. Renombrar el archivo `.env.example` a `.env` y escribir la contraseña local de PostgreSQL en `DB_PASSWORD`.
2. Abrir una terminal en esta carpeta y ejecutar:
   ```bash
   python -m venv .venv
   # En Windows:
   .venv\Scripts\activate
   # En Mac/Linux:
   source .venv/bin/activate

   pip install -r requirements.txt
   python app.py
