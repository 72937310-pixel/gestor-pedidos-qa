class InventarioError(ValueError):
    """Excepción para errores de negocio en el inventario."""


class Producto:
    def __init__(self, sku: str, nombre: str, precio: float, stock: int):
        if not sku or not sku.strip():
            raise InventarioError("El SKU no puede estar vacío.")
        if not nombre or not nombre.strip():
            raise InventarioError("El nombre del producto no puede estar vacío.")
        if precio <= 0:
            raise InventarioError("El precio debe ser mayor a cero.")
        if stock < 0:
            raise InventarioError("El stock inicial no puede ser negativo.")

        self.sku = sku.strip().upper()
        self.nombre = nombre.strip()
        self.precio = round(float(precio), 2)
        self.stock = int(stock)


class Inventario:
    def __init__(self):
        self._productos: dict[str, Producto] = {}

    def registrar_producto(self, sku: str, nombre: str, precio: float, stock: int) -> Producto:
        sku_normalizado = sku.strip().upper() if sku else ""
        if sku_normalizado in self._productos:
            raise InventarioError(f"El producto con SKU '{sku_normalizado}' ya existe.")
        producto = Producto(sku, nombre, precio, stock)
        self._productos[producto.sku] = producto
        return producto

    def obtener_producto(self, sku: str) -> Producto:
        sku_normalizado = sku.strip().upper()
        if sku_normalizado not in self._productos:
            raise InventarioError(f"Producto '{sku_normalizado}' no encontrado.")
        return self._productos[sku_normalizado]

    def agregar_stock(self, sku: str, cantidad: int) -> int:
        if cantidad <= 0:
            raise InventarioError("La cantidad a agregar debe ser mayor a cero.")
        producto = self.obtener_producto(sku)
        producto.stock += cantidad
        return producto.stock

    def descontar_stock(self, sku: str, cantidad: int) -> int:
        if cantidad <= 0:
            raise InventarioError("La cantidad a descontar debe ser mayor a cero.")
        producto = self.obtener_producto(sku)
        if cantidad > producto.stock:
            raise InventarioError(
                f"Stock insuficiente para '{producto.sku}'. Disponible: {producto.stock}."
            )
        producto.stock -= cantidad
        return producto.stock