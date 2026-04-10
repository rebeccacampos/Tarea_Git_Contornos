# Gestión de Productos - Tienda de Barrio Ultramarinos

**Descripción:**  
Este proyecto es una aplicación en Python para gestionar los productos de una pequeña tienda de barrio. Permite agregar productos, registrar ventas, actualizar el stock y visualizar la información de los productos disponibles.

## Características principales

- **Alta de productos**: Permite agregar nuevos productos a la tienda.
- **Registro de ventas**: Los clientes pueden comprar productos, actualizando automáticamente el stock.
- **Visualización de productos**: Muestra todos los productos disponibles con su precio y cantidad.
- **Búsqueda de productos**: Permite verificar si un producto existe en el inventario.
- **Actualización de stock**: Permite modificar el stock de un producto.

## Requisitos

- Python 3.x
- No se requiere ninguna librería externa para este proyecto. Todo está implementado con las funcionalidades estándar de Python.

## Uso

Para usar la aplicación, sigue estos pasos:

1. **Añadir productos**:
   - Ejecuta la función `AltaProducto` para agregar un producto a la tienda.
   
2. **Realizar una venta**:
   - Ejecuta la función `Venta` para registrar una compra. Esta función validará que los productos existen y haya stock suficiente.
   
3. **Actualizar stock**:
   - Puedes usar la función `ActualizaStock` para actualizar directamente la cantidad de un producto en stock.

**Ejemplo de uso:**

```python
# Crear productos
productos = []
Producto.AltaProducto(productos)

# Realizar una venta
Producto.Venta(productos)

# Visualizar productos
Producto.VisualizaDatos(productos)

