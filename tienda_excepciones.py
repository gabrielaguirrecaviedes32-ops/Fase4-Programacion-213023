# Importa la clase base ABC y el decorador abstractmethod para definir clases abstractas.
from abc import ABC, abstractmethod
# Importa datetime para validar fechas de vencimiento en productos perecederos.
from datetime import datetime


# Define una excepción personalizada heredando de Exception para errores propios de la tienda.
class ErrorTiendaVirtual(Exception):
    """Excepción base para errores de validación y reglas de negocio en la tienda."""
    # Mantiene la funcionalidad estándar de Exception sin agregar lógica extra aquí.
    pass


# Define una excepción específica cuando no hay suficiente inventario disponible.
class StockInsuficienteError(ErrorTiendaVirtual):
    """Se lanza cuando la cantidad solicitada supera el stock disponible."""
    # Hereda de ErrorTiendaVirtual para facilitar su captura específica o general.
    pass


# Define una excepción específica cuando el precio o un valor numérico no es válido.
class ValorInvalidoError(ErrorTiendaVirtual):
    """Se lanza cuando se ingresan precios, cantidades o descuentos inválidos."""
    # Hereda de ErrorTiendaVirtual para mantener una jerarquía clara de excepciones.
    pass


# Define la clase base abstracta Producto que será heredada por los tipos de productos.
class Producto(ABC):
    # Inicializa los atributos comunes de cualquier producto de la tienda.
    def __init__(self, nombre: str, precio: float, stock: int):
        # Valida que el nombre sea una cadena de texto no vacía.
        if not isinstance(nombre, str) or not nombre.strip():
            # Lanza la excepción personalizada si el nombre no es válido.
            raise ValorInvalidoError("El nombre del producto debe ser un texto no vacío.")
        # Valida que el precio sea numérico y mayor que cero.
        if not isinstance(precio, (int, float)) or isinstance(precio, bool) or precio <= 0:
            # Lanza ValorInvalidoError si el precio es cero, negativo o no numérico.
            raise ValorInvalidoError("El precio base debe ser un número mayor que cero.")
        # Valida que el stock sea un entero mayor o igual a cero.
        if not isinstance(stock, int) or isinstance(stock, bool) or stock < 0:
            # Lanza ValorInvalidoError si el stock es negativo o no es entero.
            raise ValorInvalidoError("El stock inicial debe ser un número entero mayor o igual a 0.")
        # Guarda el nombre limpio sin espacios extremos.
        self.nombre = nombre.strip()
        # Convierte y almacena el precio base como flotante.
        self.precio = float(precio)
        # Almacena las unidades disponibles en inventario.
        self.stock = stock

    # Declara el método abstracto que cada subclase implementará de forma polimórfica.
    @abstractmethod
    def calcular_precio_final(self) -> float:
        """Calcula el precio final según el tipo de producto."""
        # No tiene cuerpo porque es obligatorio sobrescribirlo en las clases hijas.
        pass

    # Declara el método abstracto para obtener una descripción formateada del producto.
    @abstractmethod
    def describir(self) -> str:
        """Devuelve una descripción detallada del producto."""
        # Será implementado de forma distinta en cada subclase.
        pass


# Define la subclase ProductoElectronico heredando de Producto.
class ProductoElectronico(Producto):
    # Inicializa atributos propios como los meses de garantía y descuento opcional.
    def __init__(self, nombre: str, precio: float, stock: int, garantia_meses: int = 12, descuento: float = 0.22):
        # Llama al constructor de la clase padre Producto para validar nombre, precio y stock.
        super().__init__(nombre, precio, stock)
        # Valida que la garantía sea un entero positivo.
        if not isinstance(garantia_meses, int) or isinstance(garantia_meses, bool) or garantia_meses <= 0:
            # Lanza error si la garantía es inválida.
            raise ValorInvalidoError("La garantía en meses debe ser un entero mayor que cero.")
        # Valida que el descuento esté en el rango válido de 0 a 0.90 (0% a 90%).
        if not isinstance(descuento, (int, float)) or isinstance(descuento, bool) or not (0 <= descuento < 0.9):
            # Lanza error si el descuento está fuera de rango.
            raise ValorInvalidoError("El descuento debe estar entre 0 y 0.90.")
        # Guarda los meses de garantía.
        self.garantia_meses = garantia_meses
        # Guarda el porcentaje de descuento.
        self.descuento = float(descuento)

    # Implementa polimórficamente el cálculo del precio final para electrónicos.
    def calcular_precio_final(self) -> float:
        # Aplica el descuento sobre el precio base y redondea a dos decimales.
        return round(self.precio * (1 - self.descuento), 2)

    # Implementa polimórficamente la descripción del producto electrónico.
    def describir(self) -> str:
        # Retorna la ficha resumida del producto electrónico.
        return (
            f"[Electronic] {self.nombre} - Warranty: {self.garantia_meses} months | "
            f"Price: ${self.precio:.2f} | Stock: {self.stock} -> Final Price: ${self.calcular_precio_final():.2f}"
        )


# Define la subclase ProductoAlimento heredando de Producto.
class ProductoAlimento(Producto):
    # Inicializa el alimento con fecha de vencimiento en formato AAAA-MM-DD y descuento del 20%.
    def __init__(self, nombre: str, precio: float, stock: int, fecha_vencimiento: str, descuento: float = 0.20):
        # Valida y asigna atributos base desde Producto.
        super().__init__(nombre, precio, stock)
        # Usa try-except para validar que la fecha tenga el formato correcto.
        try:
            # Convierte la cadena a objeto fecha para comprobar que sea válida.
            fecha_obj = datetime.strptime(fecha_vencimiento, "%Y-%m-%d").date()
        # Captura ValueError si el formato o la fecha no son válidos.
        except ValueError as exc:
            # Relanza como ValorInvalidoError encadenando la causa original.
            raise ValorInvalidoError("La fecha de vencimiento debe tener el formato AAAA-MM-DD.") from exc
        # Guarda la fecha formateada como texto.
        self.fecha_vencimiento = fecha_obj.isoformat()
        # Valida que el descuento esté entre 0 y 0.90.
        if not isinstance(descuento, (int, float)) or isinstance(descuento, bool) or not (0 <= descuento < 0.9):
            # Lanza error si el descuento no es válido.
            raise ValorInvalidoError("El descuento debe estar entre 0 y 0.90.")
        # Guarda el descuento aplicado.
        self.descuento = float(descuento)

    # Calcula el precio final aplicando el descuento del alimento.
    def calcular_precio_final(self) -> float:
        # Retorna el precio con descuento redondeado a dos decimales.
        return round(self.precio * (1 - self.descuento), 2)

    # Devuelve la descripción formateada del alimento.
    def describir(self) -> str:
        # Construye y retorna la cadena descriptiva.
        return (
            f"[Food] {self.nombre} - Expiry: {self.fecha_vencimiento} | "
            f"Price: ${self.precio:.2f} | Stock: {self.stock} -> Final Price: ${self.calcular_precio_final():.2f}"
        )


# Define la subclase ProductoRopa heredando de Producto.
class ProductoRopa(Producto):
    # Inicializa una prenda con talla, material y descuento del 25%.
    def __init__(self, nombre: str, precio: float, stock: int, talla: str, material: str, descuento: float = 0.25):
        # Valida y asigna los atributos base de Producto.
        super().__init__(nombre, precio, stock)
        # Verifica que la talla sea un texto no vacío.
        if not isinstance(talla, str) or not talla.strip():
            # Lanza error si la talla no es válida.
            raise ValorInvalidoError("La talla no puede estar vacía.")
        # Verifica que el material sea un texto no vacío.
        if not isinstance(material, str) or not material.strip():
            # Lanza error si el material no es válido.
            raise ValorInvalidoError("El material no puede estar vacío.")
        # Valida que el descuento esté en el rango permitido.
        if not isinstance(descuento, (int, float)) or isinstance(descuento, bool) or not (0 <= descuento < 0.9):
            # Lanza error si el descuento es inválido.
            raise ValorInvalidoError("El descuento debe estar entre 0 y 0.90.")
        # Guarda la talla normalizada.
        self.talla = talla.strip()
        # Guarda el material normalizado.
        self.material = material.strip()
        # Guarda el descuento.
        self.descuento = float(descuento)

    # Calcula el precio final para la prenda.
    def calcular_precio_final(self) -> float:
        # Aplica el descuento y redondea a dos decimales.
        return round(self.precio * (1 - self.descuento), 2)

    # Devuelve la descripción de la prenda.
    def describir(self) -> str:
        # Retorna la descripción completa del producto de ropa.
        return (
            f"[Clothing] {self.nombre} - Size: {self.talla}, Material: {self.material} | "
            f"Price: ${self.precio:.2f} | Stock: {self.stock} -> Final Price: ${self.calcular_precio_final():.2f}"
        )


# Define la clase CarritoCompras que gestiona los ítems y el proceso de compra.
class CarritoCompras:
    # Inicializa la lista de tuplas (producto, cantidad).
    def __init__(self):
        # Almacena los productos agregados junto con la cantidad solicitada.
        self.items: list[tuple[Producto, int]] = []

    # Agrega un producto al carrito validando tipo, cantidad y disponibilidad de stock.
    def agregar_producto(self, producto: Producto, cantidad: int = 1) -> None:
        # Verifica que el objeto recibido sea una instancia válida de Producto.
        if not isinstance(producto, Producto):
            # Lanza ValorInvalidoError si se pasa un objeto incompatible.
            raise ValorInvalidoError("Solo se pueden agregar instancias válidas de Producto.")
        # Verifica que la cantidad sea un entero positivo.
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            # Lanza ValorInvalidoError si la cantidad es menor o igual a cero o no es entera.
            raise ValorInvalidoError("La cantidad a agregar debe ser un número entero mayor que cero.")
        # Verifica si hay suficiente stock en el producto para la cantidad solicitada.
        if cantidad > producto.stock:
            # Lanza StockInsuficienteError cuando falta inventario.
            raise StockInsuficienteError(
                f"Stock insuficiente para '{producto.nombre}': solicitado {cantidad}, disponible {producto.stock}."
            )
        # Agrega la tupla (producto, cantidad) a la lista del carrito.
        self.items.append((producto, cantidad))

    # Calcula el total a pagar sumando polimórficamente el precio final de cada ítem.
    def calcular_total(self) -> float:
        # Inicializa el acumulador del total.
        total = 0.0
        # Recorre cada producto y cantidad en el carrito.
        for producto, cantidad in self.items:
            # Llama al método calcular_precio_final() de cada subclase y multiplica por cantidad.
            total += producto.calcular_precio_final() * cantidad
        # Retorna el total redondeado a dos decimales.
        return round(total, 2)

    # Procesa la compra descontando el stock de manera segura.
    def procesar_compra(self) -> float:
        # Verifica que el carrito no esté vacío antes de procesar.
        if not self.items:
            # Lanza ErrorTiendaVirtual si se intenta procesar un carrito vacío.
            raise ErrorTiendaVirtual("No se puede procesar la compra: el carrito está vacío.")
        # Calcula el monto total antes de descontar inventario.
        total = self.calcular_total()
        # Recorre los ítems para actualizar el stock de cada producto.
        for producto, cantidad in self.items:
            # Vuelve a comprobar disponibilidad antes de descontar.
            if cantidad > producto.stock:
                # Lanza StockInsuficienteError si el stock cambió.
                raise StockInsuficienteError(
                    f"No se pudo completar la compra de '{producto.nombre}' por falta de stock."
                )
            # Resta la cantidad comprada del stock disponible.
            producto.stock -= cantidad
        # Limpia el carrito tras finalizar la compra exitosamente.
        self.items.clear()
        # Retorna el monto total cobrado.
        return total


# Función principal que ejecuta pruebas secuenciales de casos válidos y errores controlados.
def ejecutar_pruebas_secuenciales() -> None:
    # Crea una instancia del carrito de compras.
    carrito = CarritoCompras()
    # Imprime el encabezado de ejecución secuencial.
    print("=== INICIO DE EJECUCIÓN SECUENCIAL - FASE 4 ===")

    # Bloque 1: Creación de productos y agregado válido al carrito.
    try:
        # Instancia un teléfono electrónico válido.
        smartphone = ProductoElectronico("Smartphone X", 800.00, 15, garantia_meses=12)
        # Instancia un alimento válido con fecha futura.
        leche = ProductoAlimento("Organic Milk 1L", 2.50, 50, "2026-12-30")
        # Instancia una prenda de vestir válida.
        chaqueta = ProductoRopa("Cotton Jacket", 65.00, 20, "M", "100% Cotton")
        # Agrega los tres productos al carrito.
        carrito.agregar_producto(smartphone, 1)
        carrito.agregar_producto(leche, 1)
        carrito.agregar_producto(chaqueta, 1)
    # Captura cualquier error de la tienda durante la preparación.
    except ErrorTiendaVirtual as exc:
        # Muestra el error controlado en consola.
        print(f"[Error controlado en preparación]: {exc}")
    # Se ejecuta si no hubo excepciones en el bloque try anterior.
    else:
        # Muestra el detalle polimórfico y el total calculado.
        for prod, cant in carrito.items:
            print(f"• {prod.describir()} (Qty: {cant})")
        print(f"Total calculado antes de procesar: ${carrito.calcular_total():.2f}")

    # Bloque 2: Prueba de excepción por falta de stock.
    try:
        # Intenta agregar más unidades de las que existen en stock.
        carrito.agregar_producto(smartphone, 999)
    # Captura específicamente StockInsuficienteError.
    except StockInsuficienteError as exc:
        # Informa que la excepción se manejó sin detener el programa.
        print(f"[Excepción capturada - Stock]: {exc}")

    # Bloque 3: Prueba de excepción por valor o fecha inválida.
    try:
        # Intenta crear un producto con precio negativo y fecha mal formateada.
        ProductoAlimento("Jugo", -5.0, 10, "fecha-invalida")
    # Captura específicamente ValorInvalidoError.
    except ValorInvalidoError as exc:
        # Informa que el dato inválido fue rechazado de forma segura.
        print(f"[Excepción capturada - Valor inválido]: {exc}")

    # Bloque 4: Procesamiento de compra con bloque finally para cierre controlado.
    try:
        # Procesa los productos válidos que quedaron en el carrito.
        total_pagado = carrito.procesar_compra()
        # Muestra el total final de la compra exitosa.
        print(f"[Compra exitosa] Total pagado: ${total_pagado:.2f}")
    # Captura cualquier error de la tienda al procesar.
    except ErrorTiendaVirtual as exc:
        # Muestra el mensaje de error si falla el procesamiento.
        print(f"[Error al procesar compra]: {exc}")
    # Se ejecuta siempre al finalizar el bloque try-except.
    finally:
        # Indica el cierre de la prueba secuencial.
        print("=== FIN DE EJECUCIÓN SECUENCIAL ===")


# Punto de entrada estándar del script cuando se ejecuta directamente.
if __name__ == "__main__":
    # Ejecuta la función de pruebas secuenciales.
    ejecutar_pruebas_secuenciales()
