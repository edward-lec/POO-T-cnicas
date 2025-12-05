"""
Rediseño del proyecto aplicando:
- Abstracción
- Encapsulación
- Herencia
- Polimorfismo

Este programa está completamente documentado.
Cada fórmula, cálculo, método y clase incluye comentarios explicativos.
"""


# ==========================================================
# CLASE BASE: PERSONAJE (ABSTRACCIÓN Y ENCAPSULACIÓN)
# ==========================================================

class Personaje:
    """
    Clase base que representa a un personaje genérico.
    Permite definir atributos comunes para todos los personajes.
    """

    def __init__(self, nombre, fuerza, inteligencia, defensa, vida):
        # Atributos encapsulados dentro del objeto
        self.nombre = nombre
        self.fuerza = fuerza
        self.inteligencia = inteligencia
        self.defensa = defensa
        self.vida = vida

    def atributos(self):
        """
        Muestra todos los atributos actuales del personaje.
        Similar al ejemplo simple: print_hi(name), pero ahora con múltiples valores.
        """
        print(self.nombre, ":")
        print("· Fuerza:", self.fuerza)
        print("· Inteligencia:", self.inteligencia)
        print("· Defensa:", self.defensa)
        print("· Vida:", self.vida)

    def subir_nivel(self, fuerza, inteligencia, defensa):
        """
        Aumenta los atributos del personaje usando estas fórmulas:

        nueva_fuerza = fuerza_actual + aumento
        nueva_inteligencia = inteligencia_actual + aumento
        nueva_defensa = defensa_actual + aumento

        Se realiza sumando directamente.
        """
        self.fuerza += fuerza
        self.inteligencia += inteligencia
        self.defensa += defensa

    def esta_vivo(self):
        """
        Determina si el personaje sigue vivo.
        Fórmula lógica:

            vida > 0  → True
            vida <= 0 → False
        """
        return self.vida > 0

    def morir(self):
        """Coloca la vida en cero e imprime mensaje de muerte."""
        self.vida = 0
        print(self.nombre, "ha muerto.")

    def daño(self, enemigo):
        """
        Fórmula básica del daño general:

            daño = fuerza_atacante - defensa_enemigo

        Explicación:
        - La fuerza intenta causar daño.
        - La defensa del enemigo reduce ese daño.
        """
        return self.fuerza - enemigo.defensa

    def atacar(self, enemigo):
        """
        Aplica un ataque al enemigo usando la fórmula:

            daño_final = max(0, daño_calculado)

        Esto evita daño negativo.

            vida_restante = vida_enemigo - daño_final
        """
        daño = self.daño(enemigo)
        daño = max(0, daño)  # Nunca permitir negativos

        enemigo.vida -= daño
        print(f"{self.nombre} ha realizado {daño} puntos de daño a {enemigo.nombre}")

        if enemigo.esta_vivo():
            print(f"Vida restante de {enemigo.nombre}: {enemigo.vida}")
        else:
            enemigo.morir()


# ==========================================================
# SUBCLASE: GUERRERO (HERENCIA + POLIMORFISMO)
# ==========================================================

class Guerrero(Personaje):
    """Personaje especializado en ataques físicos."""

    def __init__(self, nombre, fuerza, inteligencia, defensa, vida, espada):
        super().__init__(nombre, fuerza, inteligencia, defensa, vida)
        self.espada = espada  # Potencia del arma

    def atributos(self):
        """Sobrescribe para incluir el arma."""
        super().atributos()
        print("· Espada:", self.espada)

    def daño(self, enemigo):
        """
        Fórmula del daño del guerrero:

            daño = (fuerza * espada) - defensa_enemigo

        Donde:
        - fuerza: fuerza base del guerrero
        - espada: multiplicador del arma
        """
        return (self.fuerza * self.espada) - enemigo.defensa


# ==========================================================
# SUBCLASE: MAGO (HERENCIA + POLIMORFISMO)
# ==========================================================

class Mago(Personaje):
    """Personaje especializado en hechizos."""

    def __init__(self, nombre, fuerza, inteligencia, defensa, vida, libro):
        super().__init__(nombre, fuerza, inteligencia, defensa, vida)
        self.libro = libro  # Multiplicador de hechizo

    def atributos(self):
        """Incluye libro mágico."""
        super().atributos()
        print("· Libro mágico:", self.libro)

    def daño(self, enemigo):
        """
        Fórmula del daño del mago:

            daño = (inteligencia * libro) - defensa_enemigo

        Explicación:
        - la inteligencia define el poder mágico
        - el libro multiplica esa potencia
        """
        return (self.inteligencia * self.libro) - enemigo.defensa


# ==========================================================
# FUNCIÓN DE COMBATE (SIMULACIÓN)
# ==========================================================

def combate(jugador_1, jugador_2):
    """
    Simula un combate por turnos entre 2 personajes.

    Flujo:
    1. jugador_1 ataca
    2. jugador_2 ataca (solo si vive)
    3. repetir hasta que uno muere
    """
    turno = 1

    while jugador_1.esta_vivo() and jugador_2.esta_vivo():
        print(f"\n=========== TURNO {turno} ===========")

        print(f">>> Turno de {jugador_1.nombre}:")
        jugador_1.atacar(jugador_2)

        if jugador_2.esta_vivo():
            print(f">>> Turno de {jugador_2.nombre}:")
            jugador_2.atacar(jugador_1)

        turno += 1

    print("\n=========== RESULTADO FINAL ===========")

    if jugador_1.esta_vivo():
        print("Ganador:", jugador_1.nombre)
    else:
        print("Ganador:", jugador_2.nombre)


# ==========================================================
# OBJETOS Y EJECUCIÓN FINAL
# ==========================================================

if __name__ == "__main__":
    # Personajes finales con nombres corregidos y valores modificados
    personaje_1 = Guerrero("Juan", 22, 7, 5, 120, 6)
    personaje_2 = Mago("Eva", 6, 25, 4, 90, 5)

    print("\n--- ATRIBUTOS INICIALES ---")
    personaje_1.atributos()
    personaje_2.atributos()

    combate(personaje_1, personaje_2)
