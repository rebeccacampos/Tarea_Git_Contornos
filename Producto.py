#from Proveedor import * --> no hace falta ya que no lo usamos en esta clase

class Producto:
    """
    Esta clase proporciona funciones para gestionar los productos de una pequeña tienda de barrio.
    Incluye los siguientes métodos:
        - El constructor con los atributos 'nome', 'precio', 'cantidade' y 'proveedores'
        - Métodos get de los atributos ('nome', 'precio' y 'cantidade'):
            getNome
            getPrecio
            getCantidade
        - Método para dar de alta un producto: AltaProducto 
        - Método para registrar una venta: Venta
        - Método para actualizar el stock cuando se realiza una venta: ActualizaStockVenta
        - Método para saber si un producto en concreto existe: BuscaProducto
        - Método para actualizar el stock directamente: ActualizaStock
        - Método que visualiza todos los productos: VisualizaDatos

    """
    def __init__(self):
        """
        Constructor que inicializa un objeto con los atributos:
            'nome': llama al método getNome --> Indica el nombre del producto
            'precio': llama al método getPrecio --> Indica el precio del producto
            'cantidade': llama al método getCantidade --> Indica la cantidad de stock del producto
            'proveedores': inicializa una lista vacia --> Es la lista de proveedores que se encargan de la distribución de este producto 
        """
        self.nome=Producto.getNome()
        self.precio=Producto.getPrecio()
        self.cantidade=Producto.getCantidade()
        self.proveedores=[] #list()

    @staticmethod
    def getNome():
        """
        Return:
            Devuelve el nombre del producto
        """
        nome=input("Indica o nome do producto: ")
        return nome

    @staticmethod
    def getPrecio():
        """
        Return:
            Devuelve el precio del producto
        """
        precio=float(input("Indica o precio do producto: "))
        return precio
    
    @staticmethod
    def getCantidade():
        """
        Return:
            Devuelve la cantidad en stock del producto
        """
        cant=int(input("Indica as unidades disponibles do producto: "))
        return cant
    
    @staticmethod
    def AltaProducto(totalproductos):
        """
        Método que da de alta un nuevo producto y lo añade a la lista de todos los productos.
        Args:
            totalproductos: lista que incluye todos los productos (objetos) de la tienda.
        """
        novo_producto=Producto()
        totalproductos.append(novo_producto)
        
    @staticmethod
    def Venta(listaproductos):
        """
        Método que:
            - Registra una venta que puede incluir varios productos
            - Valida que esos productos existen y están en stock
            - Actualiza el stock tras la venta de cada producto
            - Indica el importe total de la venta
        Args: 
            listaproductos: lista que incluye todos los productos (objetos) de la tienda.
        """
        importetotalcompra=0
        maisproductos="s"
        while maisproductos == "s":
            producto_a_comprar=input("Indica que producto quere comprar: ")
            for producto in listaproductos:
                if producto.nome==producto_a_comprar:
                    print(f"Temos '{producto.cantidade}' unidades disponibles do '{producto.nome}'")
                    cantidade_producto=int(input(f"Indica as unidades que quere comprar do producto {producto_a_comprar}: "))
                    if producto.cantidade >= cantidade_producto:
                        importetotalproducto = cantidade_producto * producto.precio
                        producto.ActualizaStockVenta(cantidade_producto)

                        print(f"Se añadiron {cantidade_producto} unidades do producto '{producto.nome}' un total de {importetotalproducto}€")

            importetotalcompra+=importetotalproducto       
            maisproductos=input("Quere comprar algún producto mais? s|n : ")
        
        print(f"O importe total da sua compra é: {importetotalcompra}€")

    def ActualizaStockVenta(self, cantidadeproducto):
        """
        Método utilizado en la funcion Venta para actualizar el stock cuando se realiza una venta.
        Args:
            cantidadeproducto: indica las unidades que se compran del producto y por lo tanto las que se restan del stock.
        """
        self.cantidade = self.cantidade-cantidadeproducto
    
    @staticmethod
    def BuscaProducto(listaproductos, productobuscar):
        """
        Método para saber si un producto en concreto existe.
        Args:
            listaproductos: lista que incluye todos los productos (objetos) de la tienda.
            productobuscar: nombre del producto que queremos comprobar que exista.
        Return:
            Devuelve el producto de tipo objeto si existe y si no devuelve None.
        """

        for prod in listaproductos:
            if prod.nome==productobuscar:
                return prod

    def ActualizaStock(self):
        """
        Método para actualizar el stock de un producto directamente.        
        """
        nuevo_stock=int(input("Indica o novo stock (total unidades disponibles): "))
        self.cantidade=nuevo_stock
        

    @staticmethod
    def VisualizaDatos(listaproductos):
        """
        Método que visualiza todos los productos existentes en la lista de productos.
        Args:
            listaproductos: lista que incluye todos los productos (objetos) de la tienda.
        """
        for producto in listaproductos:
            print(f"Nombre del Producto: {producto.nome}")
            print(f"      Precio: {producto.precio}")
            print(f"      Cantidade: {producto.cantidade}")
            try:
                for proveedor in producto.proveedores:
                    print(f"      Proveedor:")
                    print(f"         Nombre: {proveedor.nome}")
                    print(f"         Codigo: {proveedor.cod}")
            except:
                print("Este producto no tiene aun proveedores asignados")