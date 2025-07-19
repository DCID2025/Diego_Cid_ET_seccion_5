def stock_marca(lst_productos: dict, lst_stock: dict, marca_buscada: str) -> int:
        suma = 0
        for codigo, info in lst_productos.items():
                if marca_buscada == info[0]:
                        marca = info[0]
                        suma = suma + lst_stock[codigo][1]
                        print(f"El stock total de la marca {marca} es de {suma} productos.")
                        return suma
                return False
        return False

def busqueda_precio(lst_productos: dict, lst_stock: dict, p_min: int, p_max: int) -> None:
        for codigo, info in lst_stock.items():
                precio = info[0]
                stock = info[1]
                marca = lst_productos[codigo][0]
                if precio >= p_min and precio <= p_max and stock > 0:
                        print(f"El producto código: {codigo} de marca {marca} está disponibe.")

def actualizar_precio(lst_stock: dict, codigo: str, nuevo_precio: int) -> bool:
        if codigo in lst_stock:
                lst_stock[codigo][0] = nuevo_precio
                return True
        return False


def menu():
        productos = {'C-123': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i5', 'Nvidia GTX1050'],
                'C-111': ['lenovo', 14, '4GB', 'SSD', '512GB', 'Intel Core i5', 'Nvidia GTX1050'],
                'C-234': ['Asus', 14, '16GB', 'SSD', '256GB', 'Intel Core i7', 'Nvidia RTX2080Ti'],
                'C-456': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i3', 'integrada'],
                'C-1222': ['Asus', 15.6, '8GB', 'DD', '1T', 'Intel Core i7', 'Nvidia GTX1050'],
                'C-477': ['lenovo', 14, '6GB', 'DD', '1T', 'AMD Ryzen 5', 'integrada'],
                'C-334': ['lenovo', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 7', 'Nvidia GTX1050'],
                'C-2906': ['Dell', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 3', 'Nvidia GTX1050']}
        stock = {'C-123': [387990,10], 
                'C-111': [327990,4], 
                'C-234': [424990,1],
                'C-456': [664990,21], 
                'C-477': [290890,32], 
                'C-334': [444990,7],
                'C-1222': [749990,2], 
                'C-2906': [349990,1]}
        while True:
                print("\n")
                print("-"*50)
                print("Gestión de Stock")
                print("-"*50)
                print("1.       Buscar Stock.")
                print("2.       Buscar por precio.")
                print("3.       Actualizar precio.")
                print("4.       Salir.")
                opc = input("¿Qué opción desea ejecutar?: ").strip()
                if opc == "1":
                        marca_buscada = input("¿Qué marca desea buscar?: ").strip()
                        if marca_buscada == "":
                                print("Marca buscada no puede estar vacío.")
                        else:
                                stock_marca(productos, stock, marca_buscada)
                if opc == "2":
                        try:
                                p_min = int(input("¿Cuál es el precio mínimo?: "))
                        except ValueError:
                                print("Precio mínimo sólo puede ser un número entero.")
                        else:
                                if p_min < 0:
                                        print("El precio mínimo no puede ser menor a cero.")
                                else:
                                        try:
                                                p_max = int(input("¿Cuál es el precio máximo?: "))
                                        except ValueError:
                                                print("Precio máximo sólo puede ser un número entero.")
                                        else:
                                                if p_max < 0:
                                                        print("El precio máximo no puede ser menor a cero.")
                                                else:
                                                        if busqueda_precio(productos, stock, p_min, p_max):
                                                                print("Se encontró el producto por el precio indicado.")
                if opc == "3":
                        codigo = input("¿A qué código quiere modificar el precio?: ").strip()
                        if codigo == "":
                                print("El codigo no puede estar vacío.")
                        else:
                                try:
                                        nuevo_precio = int(input("¿Cuál es el nuevo precio?: "))
                                except ValueError:
                                        print("El nuevo precio sólo puede ser un número entero.")
                                else:
                                        if nuevo_precio < 0:
                                                print("El nuevo precio no puede ser menor a cero.")
                                        else:
                                                if actualizar_precio(stock, codigo, nuevo_precio):
                                                        print("El nuevo precio se actualizó con éxito.")
                                                else:
                                                        print("No fue posible actualizar el precio.")

if __name__ == "__main__":
        menu()