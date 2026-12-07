class ProductoCosmetico:
    def __init__(
        self, producto_id, sku, producto_nombre, marca, tono_presentacion,
        precio_compra, precio_venta, stock_actual, stock_minimo,
        fecha_vencimiento, categoria_nombre
    ):
        self.producto_id = producto_id
        self.sku = sku
        self.producto_nombre = producto_nombre
        self.marca = marca
        self.tono_presentacion = tono_presentacion or "Estándar"
        self.precio_compra = precio_compra
        self.precio_venta = precio_venta
        self.stock_actual = stock_actual
        self.stock_minimo = stock_minimo
        self.fecha_vencimiento = fecha_vencimiento
        self.categoria_nombre = categoria_nombre

    def es_stock_bajo(self):

        return self.stock_actual <= self.stock_minimo