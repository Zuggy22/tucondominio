class Departamento:
    # Atributo de clase: Afecta a todas las instancias
    valor_uf = 38000.0

    def __init__(self, nro_unidad, propietario, metros_cuadrados, deuda_inicial=0):
        self.nro_unidad = nro_unidad
        self.propietario = propietario
        self.metros_cuadrados = metros_cuadrados
        # Atributo privado usando convención
        self._saldo_gastos_comunes = deuda_inicial

    @classmethod
    def cambiar_valor_uf(cls, nuevo_valor):
        """Actualiza la UF para todas las unidades"""
        cls.valor_uf = nuevo_valor
        print(f"--- Valor UF actualizado a: ${cls.valor_uf} ---")

    def pagar_gastos(self, monto):
        """Setter inteligente: Solo acepta montos positivos"""
        if monto > 0:
            self._saldo_gastos_comunes -= monto
            print(f"Pago de ${monto} registrado para la unidad {self.nro_unidad}.")
        else:
            print("Error: El monto a pagar debe ser positivo.")

    def __str__(self):
        """Reporte legible (Aviso de cobro) """
        return (f"Unidad: {self.nro_unidad} | Propietario: {self.propietario} | "
                f"Deuda Total: ${self._saldo_gastos_comunes:,.0f}")

class Conserjeria:
    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono

class Edificio:
    def __init__(self, nombre_edificio, nombre_conserje, tel_conserje):
        self.nombre_edificio = nombre_edificio
        # Composición: El edificio crea su propia administración
        self.administracion = Conserjeria(nombre_conserje, tel_conserje)
        # Agregación: Lista de departamentos
        self.departamentos = []

    def agregar_departamento(self, departamento):
        """Agrega un objeto Departamento a la lista """
        self.departamentos.append(departamento)

    def buscar_departamento(self, dato):
        """Búsqueda por número (int) o propietario (str) """
        for depto in self.departamentos:
            if isinstance(dato, int) and depto.nro_unidad == dato:
                return depto
            elif isinstance(dato, str) and depto.propietario.lower() == dato.lower():
                return depto
        return "No se encontró el departamento."

# 1. Crear el Edificio
mi_edificio = Edificio("Torre Central", "Carlos Iturra", "+56912345678")

# 2. Crear Departamentos y agregarlos
depto1 = Departamento(301, "Juan Perez", 60, 150000)
depto2 = Departamento(402, "Maria Soto", 75, 200000)
mi_edificio.agregar_departamento(depto1)
mi_edificio.agregar_departamento(depto2)

# 3. Probar Búsqueda
print(mi_edificio.buscar_departamento(301)) # Por número
print(mi_edificio.buscar_departamento("Maria Soto")) # Por nombre

# 4. Actualizar UF para todos
Departamento.cambiar_valor_uf(39000)

# 5. Realizar un pago
depto1.pagar_gastos(100000)
print(depto1) # Ver estado final