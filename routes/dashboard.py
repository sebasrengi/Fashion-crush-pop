from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from db import (
    obtener_productos_activos,
    obtener_categorias,
    obtener_proveedores,
    insertar_producto_sp,
    eliminar_producto_logico,
    registrar_movimiento_sp
)

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/dashboard')

@dashboard_bp.route('/')
def index():
    if 'usuario_id' not in session and 'usuario' not in session:
        flash('Inicia sesión para ver el inventario.', 'error')
        return redirect(url_for('auth.login'))

    productos = obtener_productos_activos()
    categorias = obtener_categorias()
    proveedores = obtener_proveedores()
    usuario = session.get('usuario_nombre') or session.get('usuario', 'Administrador')

    return render_template(
        'dashboard/index.html',
        productos=productos,
        categorias=categorias,
        proveedores=proveedores,
        usuario=usuario
    )

@dashboard_bp.route('/productos/crear', methods=['POST'])
def crear_producto():
    try:
        usuario_id = session.get('usuario_id', 1)
        prov_raw = request.form.get('proveedor_id')
        proveedor_id = int(prov_raw) if prov_raw else None
        precio_compra = float(request.form['precio_compra'])

        datos = (
            request.form['sku'].strip(),
            request.form['producto_nombre'].strip(),
            request.form['marca'].strip(),
            request.form.get('tono_presentacion', '').strip() or None,
            request.form.get('producto_descripcion', '').strip() or None,
            precio_compra,
            float(request.form['precio_venta']),
            int(request.form['stock_inicial']),
            int(request.form['stock_minimo']),
            request.form.get('fecha_vencimiento') or None,
            int(request.form['categoria_id']),
            int(usuario_id),
            proveedor_id,
            precio_compra
        )
        insertar_producto_sp(datos)
        flash('Producto registrado correctamente en PostgreSQL.', 'success')
    except Exception as e:
        flash(f'Error al crear producto: {str(e).splitlines()[0]}', 'error')

    return redirect(url_for('dashboard.index'))


@dashboard_bp.route('/productos/<int:producto_id>/eliminar', methods=['POST'])
def borrar_producto(producto_id):
    try:
        eliminar_producto_logico(producto_id)
        flash('Producto eliminado correctamente.', 'success')
    except Exception as e:
        flash(f'Error al eliminar producto: {str(e).splitlines()[0]}', 'error')

    return redirect(url_for('dashboard.index'))

@dashboard_bp.route('/movimientos', methods=['POST'])
def registrar_movimiento():
    try:
        usuario_id = session.get('usuario_id', 1)
        registrar_movimiento_sp(
            int(request.form['producto_id']),
            int(usuario_id),
            request.form['tipo_movimiento'],
            int(request.form['cantidad']),
            request.form.get('motivo', '').strip()
        )
        flash('Movimiento de stock aplicado correctamente.', 'success')
    except Exception as e:
        flash(f'Error en movimiento: {str(e).splitlines()[0]}', 'error')

    return redirect(url_for('dashboard.index'))