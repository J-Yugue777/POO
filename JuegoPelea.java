// // // // //programacion orientada a objetos en java 1_27-10-2025

// // class Persona {
// //     String nombre;
// //     int edad;
// //     public Persona(String nombre, int edad) {
// //         this.nombre = nombre;
// //         this.edad = edad;
// //     }
// //     public void mosInfo() {
// //         System.out.println("Nombre: " + nombre);
// //         System.out.println("Edad: " + edad);
// //         System.out.println("hola mi nombre es " + nombre + " y tengo " + edad + " años");           
// //     }
// // }
// // public class codig1 {
// //     public static void main(String[] args) {
// //         Persona persona1 = new Persona("Juan", 25);
// //         persona1.mosInfo();
// //     }
// // }

// // ejercicio 2 -  circulo area y circunferencia en java

// class circulo {
//     double circumferencia;
//     double radio;
//     public circulo(double circumferencia, double radio) {
//         this.circumferencia = circumferencia;
//         this.radio = radio;
//     }
//     public void calcular() {
//         double area = 3.14 * (radio * radio);
//         double circumferencia = 2 * 3.14 * radio;
//         System.out.println("El area del circulo es: " + area + " y la circunferencia es: " + circumferencia);
//     }
// }
// public class codig1 {
//     public static void main(String[] args) {
//         java.util.Scanner scanner = new java.util.Scanner(System.in);
//         System.out.print("Ingrese el radio del circulo: ");
//         double radio = scanner.nextDouble();
//         circulo area_final = new circulo(0, radio);
//         area_final.calcular();
//         scanner.close();
//     }
// }


//PROGRAMACION ORIENTADA A OBJETOS JUEGO DE LUCHAS

import java.util.Random;

class Luchador {
    protected String nombre;
    protected int vida;
    protected int vidaMaxima;
    protected int ataque;
    protected int defensa;
    protected boolean estaVivo;
    protected Random random;
    
    public Luchador(String nombre, int vida, int ataque, int defensa) {
        this.nombre = nombre;
        this.vida = vida;
        this.vidaMaxima = vida;
        this.ataque = ataque;
        this.defensa = defensa;
        this.estaVivo = true;
        this.random = new Random();
    }
    public int atacar(Luchador objetivo) {
        int danioBase = this.ataque;
        int danioReal = Math.max(0, danioBase - objetivo.defender());
        objetivo.recibirDanio(danioReal);
        System.out.println(this.nombre + " ataca a " + objetivo.nombre + 
                          " causando " + danioReal + " de daño");
        return danioReal;
    }
    
    public void recibirDanio(int danio) {
        this.vida -= danio;
        if (this.vida <= 0) {
            this.vida = 0;
            this.estaVivo = false;
            System.out.println(this.nombre + " ha sido derrotado");
        }
    }
    
    public int defender() {
        return this.defensa + random.nextInt(4);
    }
    
    public void habilidadEspecial(Luchador objetivo) {
        int danio = (int)(this.ataque * 1.5);
        objetivo.recibirDanio(danio);
        System.out.println(this.nombre + " usa habilidad especial básica: " + 
                          danio + " de daño");
    }
    
    public void mostrarEstado() {
        int porcentaje = (int)((double)this.vida / this.vidaMaxima * 20);
        String barraVida = "█".repeat(Math.max(0, porcentaje));
        System.out.printf("\n%s: [%-20s] %d/%d HP\n", 
                         this.nombre, barraVida, this.vida, this.vidaMaxima);
    }
    
    public boolean getEstaVivo() { return this.estaVivo; }
    public String getNombre() { return this.nombre; }
    public int getVida() { return this.vida; }
    public int getVidaMaxima() { return this.vidaMaxima; }
}
class LuchadorRapido extends Luchador {
    private int velocidad;
    
    public LuchadorRapido(String nombre, int vida, int ataque, int defensa, int velocidad) {
        super(nombre, vida, ataque, defensa);
        this.velocidad = velocidad;
    }
    
    @Override
    public void habilidadEspecial(Luchador objetivo) {
        System.out.println(this.nombre + " usa habilidad especial");
        double danio1 = this.ataque * 0.7;
        double danio2 = this.ataque * 0.7;
        
        objetivo.recibirDanio((int)danio1);
        System.out.printf("Primer golpe: %.1f de daño\n", danio1);
        
        if (objetivo.getEstaVivo()) {
            objetivo.recibirDanio((int)danio2);
            System.out.printf("Segundo golpe: %.1f de daño\n", danio2);
        }
        
        double danioTotal = danio1 + danio2;
        System.out.printf(" Daño total: %.1f\n", danioTotal);
    }
}

class LuchadorFuerte extends Luchador {
    private int fuerzaBruta;
    
    public LuchadorFuerte(String nombre, int vida, int ataque, int defensa, int fuerzaBruta) {
        super(nombre, vida, ataque, defensa);
        this.fuerzaBruta = fuerzaBruta;
    }
    
    @Override
    public void habilidadEspecial(Luchador objetivo) {
        System.out.println(this.nombre + " usa critico ");
        int danio = this.ataque + this.fuerzaBruta;
        double defensaIgnorada = objetivo.defensa * 0.5;
        double danioReal = danio - defensaIgnorada;
        
        objetivo.recibirDanio((int)danioReal);
        System.out.printf("Daño masivo: %.1f (ignora 50%% de defensa)\n", danioReal);
    }
}


class Juego {
    private Luchador jugador1;
    private Luchador jugador2;
    private int turno;
    private Random random;
    
    public Juego(Luchador jugador1, Luchador jugador2) {
        this.jugador1 = jugador1;
        this.jugador2 = jugador2;
        this.turno = 1;
        this.random = new Random();
    }
    
    public void iniciarBatalla() {
        System.out.println("\n" + "=".repeat(50));
        System.out.println("Inicio de pelea");
        System.out.println("=".repeat(50));
        System.out.println("\n" + jugador1.getNombre() + " VS " + jugador2.getNombre() + "\n");
        
        while (jugador1.getEstaVivo() && jugador2.getEstaVivo()) {
            System.out.println("\n" + "─".repeat(50));
            System.out.println("turbo" + turno);
            System.out.println("─".repeat(50));
            
            // Mostrar estado
            jugador1.mostrarEstado();
            jugador2.mostrarEstado();
            System.out.println();
        
            if (jugador1.getEstaVivo()) {
                turnoJugador(jugador1, jugador2);
            }
            
            if (!jugador2.getEstaVivo()) {
                break;
            }

            if (jugador2.getEstaVivo()) {
                turnoJugador(jugador2, jugador1);
            }
            
            turno++;
        }
        
        mostrarResultado();
    }
    
    private void turnoJugador(Luchador atacante, Luchador defensor) {
        String accion = random.nextBoolean() ? "ataque" : "especial";
        
        if (accion.equals("especial")) {
            atacante.habilidadEspecial(defensor);
        } else {
            atacante.atacar(defensor);
        }
    }
    
    private void mostrarResultado() {
        System.out.println("\n" + "=".repeat(50));
        System.out.println("final batalla");
        System.out.println("=".repeat(50));
        
        if (jugador1.getEstaVivo()) {
            System.out.println("\n¡" + jugador1.getNombre() + " es el ganador");
            System.out.println("Vida restante: " + jugador1.getVida() + "/" + 
                             jugador1.getVidaMaxima());
        } else {
            System.out.println("\n¡" + jugador2.getNombre() + " es el ganador");
            System.out.println("Vida restante: " + jugador2.getVida() + "/" + 
                             jugador2.getVidaMaxima());
        }
        
        System.out.println("\n" + "=".repeat(50));
    }
}
public class JuegoPelea {
    public static void main(String[] args) {
        System.out.println("\n juego de pelea\n");
        LuchadorRapido ryu = new LuchadorRapido("terry", 100, 15, 8, 18);
        LuchadorFuerte ken = new LuchadorFuerte("rugal", 120, 18, 12, 22);
        
        
        Luchador dummy1 = new Luchador("Dummy1", 50, 0, 0);
        Luchador dummy2 = new Luchador("Dummy2", 50, 0, 0);
        
        ryu.habilidadEspecial(dummy1);
        System.out.println();
        ken.habilidadEspecial(dummy2);
        
        System.out.println("\n" + "=".repeat(50));
        System.out.println("\nPresiona ENTER para comenzar...");
        try {
            System.in.read();
        } catch (Exception e) {}
        
        Juego batalla = new Juego(ryu, ken);
        batalla.iniciarBatalla();
    }
}
