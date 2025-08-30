from clases.automovil import Automovil


auto1 = Automovil(
    fecha_fabricacion="2006-04-12",
    vin_chasis="1FA6P8SJ0P5501234",
    vin_motor="MTR12345GTD67890",
    marca="FORD",
    modelo="Mustang GTD",
    precio=325000
)


auto1.mostrar_datos()
