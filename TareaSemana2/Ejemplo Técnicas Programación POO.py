"""
Rediseño del proyecto aplicando:
- Abstracción
- Encapsulación
- Herencia
- Polimorfismo

Cada fórmula, cálculo y método incluye comentarios explicativos.
"""


# ==========================================================
# CLASE BASE: PERSONAJE (ABSTRACCIÓN Y ENCAPSULACIÓN)
# ==========================================================

class Personaje:
    """
    Representa un personaje genérico.
    Contiene atributos básicos y comportamientos comunes.
    """

    def __init__(self, nombre, fuerza, inteligencia, defensa, vida):
        # Encapsulación: cada personaje tiene sus propios atributos internos
        self.nombre = nombre
        self.fuerza = fuerza
        self.inteligencia = inteligencia
        self.defensa = defensa
        self.vida = vida

    def atributos(self):
        """Muestra los atributos actuales del personaje."""
        print(self.nombre, ":", sep="")
        print("· Fuerza:", self.fuerza)
        print("· Inteligencia:", self.inteligencia)
        print("· Defensa:", self.defensa)
        print("· Vida:", self.vida)

    def subir_nivel(self, fuerza, inteligencia, defensa):
        """
        Incrementa atributos.

        Fórmulas explicadas:
        - nueva_fuerza = fuerza_actual + incremento
        - nueva_inteligencia = inteligencia_actual + incremento
        - nueva_defensa = defensa_actual + incremento
        """
        self.fuerza += fuerza
        self.inteligencia += inteligencia
        self.defensa += defensa

    def esta_vivo(self):
        """
        Fórmula lógica:
        Un personaje está vivo si su vida > 0
        """
        return self.vida > 0

    def morir(self):
        """Si la vida baja a cero, el personaje muere."""
        self.vida = 0
        print(self.nombre, "ha muerto")

    def daño(self, enemigo):
        """
        Fórmula básica del daño:
        daño = fuerza_del_atacante - defensa_del_enemigo

        Explicación:
        - La fuerza intenta causar daño
        - La defensa del enemigo reduce el daño final
        """
        return self.fuerza - enemigo.defensa

    def atacar(self, enemigo):
        """
        Ejecuta un ataque:

        Fórmula del daño aplicado:
        daño_final = max(0, daño)  # nunca debe ser negativo
        vida_restante = vida_enemigo - daño_final
        """

        daño = self.daño(enemigo)
        daño = max(0, daño)  # evita valores negativos

        enemigo.vida -= daño

        print(f"{self.nombre} ha realizado {daño} puntos de daño a {enemigo.nombre}")

        if enemigo.esta_vivo():
            print(f"Vida de {enemigo.nombre}: {enemigo.vida}")
        else:
            enemigo.morir()


# ==========================================================
# SUBCLASE: GUERRERO (HERENCIA + POLIMORFISMO)
# ==========================================================

class Guerrero(Personaje):
    """Personaje especializado en ataques físicos con espada."""

    def __init__(self, nombre, fuerza, inteligencia, defensa, vida, espada):
        super().__init__(nombre, fuerza, inteligencia, defensa, vida)
        self.espada = espada  # potencia del arma

    def atributos(self):
        """Sobrescribe para incluir arma."""
        super().atributos()
        print("· Espada:", self.espada)

    def daño(self, enemigo):
        """
        Fórmula del guerrero:

        daño = (fuerza * espada) - defensa_enemigo

        Explicación:
        - La espada multiplica la fuerza del guerrero
        - La defensa reduce el daño resultante
        """
        return (self.fuerza * self.espada) - enemigo.defensa


# ==========================================================
# SUBCLASE: MAGO (HERENCIA + POLIMORFISMO)
# ==========================================================

class Mago(Personaje):
    """Personaje especializado en magia."""

    def __init__(self, nombre, fuerza, inteligencia, defensa, vida, libro):
        super().__init__(nombre, fuerza, inteligencia, defensa, vida)
        self.libro = libro  # potencia del hechizo

    def atributos(self):
        """Incluye su libro mágico."""
        super().atributos()
        print("· Libro mágico:", self.libro)

    def daño(self, enemigo):
        """
        Fórmula del mago:

        daño = (inteligencia * libro) - defensa_enemigo

        Explicación:
        - La inteligencia es la base del daño mágico
        - El libro multiplica ese daño
        """
        return (self.inteligencia * self.libro) - enemigo.defensa


# ==========================================================
# FUNCIÓN DE COMBATE
# ==========================================================

def combate(jugador_1, jugador_2):
    """
    Simula un combate por turnos.

    El flujo es:
    1. jugador_1 ataca
    2. si jugador_2 vive, ataca
    3. repite hasta que alguien muera
    """

    turno = 1

    while jugador_1.esta_vivo() and jugador_2.esta_vivo():
        print(f"\n=========== TURNO {turno} ===========")
        print(f">>> Acción de {jugador_1.nombre}:")
        jugador_1.atacar(jugador_2)

        if jugador_2.esta_vivo():
            print(f">>> Acción de {jugador_2.nombre}:")
            jugador_2.atacar(jugador_1)

        turno += 1

    print("\n=========== RESULTADO FINAL ===========")

    if jugador_1.esta_vivo():
        print("Ganador:", jugador_1.nombre)
    elif jugador_2.esta_vivo():
        print("Ganador:", jugador_2.nombre)
    else:
        print("Empate")


# ==========================================================
# OBJETOS Y EJECUCIÓN
# ==========================================================

if __name__ == "__main__":
    # Valores de el guerrero y el mago y atributos
    personaje_1 = Guerrero("Karen", 18, 8, 6, 110, 5)
    personaje_2 = Mago("Edward", 7, 20, 3, 95, 4)

    print("\n--- ATRIBUTOS INICIALES ---")
    personaje_1.atributos()
    personaje_2.atributos()

    combate(personaje_1, personaje_2)
