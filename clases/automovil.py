
from clases.vehiculo import Vehiculo

class Automovil(Vehiculo):
    def __init__(self, fecha_fabricacion, vin_chasis, vin_motor, marca, modelo, precio):
        super().__init__(fecha_fabricacion, vin_chasis, vin_motor)
        self.marca = marca
        self.modelo = modelo
        self.precio = precio

    def get_marca(self):
        return self.marca

    def get_modelo(self):
        return self.modelo

    def get_precio(self):
        return self.precio

    def mostrar_datos(self):
        print(" Información del Automóvil:")
        print(f"Fecha de fabricación: {self.get_fecha_fabricacion()}")
        print(f"VIN Chasis: {self.get_vin_chasis()}")
        print(f"VIN Motor: {self.get_vin_motor()}")
        print(f"Marca: {self.get_marca()}")
        print(f"Modelo: {self.get_modelo()}")
        print(f"Precio: ${self.get_precio():,.2f}")
