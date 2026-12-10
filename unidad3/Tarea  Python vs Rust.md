# Práctica: comparación entre Python y en Rust

**Fundamentos de Programación · Primer cuatrimestre**

**Modalidad:** en parejas
**Entrega:** un documento con las capturas y respuestas de cada ejercicio, subido a Classroom

---

## Objetivo

Comparar cómo se escribe el mismo programa en Python y en Rust, encontrar las diferencias e investigar para qué se usa Rust. No necesitas saber Rust: en los ejercicios solo vas a copiar, ejecutar y observar.

## Cómo trabajar

1. **Python:** ejecuta cada código en tu computadora o en el editor que usamos en clase.
2. **Rust:** entra a **https://play.rust-lang.org**, borra el código que aparece, pega el código de Rust y pulsa **Run**. La salida aparece abajo.
3. En cada ejercicio entrega:
   - Una captura de la salida de **los dos** programas.
   - La respuesta a las preguntas.

> Si en Rust aparece un mensaje en amarillo que dice `warning`, es solo un aviso: el programa sí se ejecutó. Los errores aparecen en rojo con la palabra `error`.

---

## Ejercicio 1. Hola, mundo

**Python**
```python
print("Hola, mundo")
```

**Rust**
```rust
fn main() {
    println!("Hola, mundo");
}
```

**Responde:**
- ¿Cuántas líneas necesita cada uno?
py 1 rust 3
- En Rust, ¿qué crees que significa `fn main()`?
define la función principal
- Escribe dos diferencias que veas.
el proceso es mas corto con py y el print en rust
---

## Ejercicio 2. Variables

**Python**
```python
x = 5
x = 6
print(x)
```

**Rust**
```rust
fn main() {
    let mut x = 5;
    x = 6;
    println!("{}", x);
}
```

**Responde:**
- ¿Qué palabras usa Rust para crear una variable que Python no usa?
fn let y mut 
- Ahora **borra la palabra `mut`** en Rust y vuelve a ejecutar. ¿Qué pasa? Copia la primera línea del mensaje
.marca error
- ¿Qué crees que significa `mut`?
mutable
---

## Ejercicio 3. División

**Python**
```python
print(7 / 2)
print(7.0 / 2.0)
```

**Rust**
```rust
fn main() {
    println!("{}", 7 / 2);
    println!("{}", 7.0 / 2.0);
}
```

**Responde:**
- ¿Los dos lenguajes dan el mismo resultado en la primera línea?
no
- ¿Por qué crees que Rust da otro resultado? (pista: tipos de dato `int` y `float`)
porque uno pone decimales y otro no

---

## Ejercicio 4. Condicional `if`

**Python**
```python
edad = 17

if edad >= 18:
    print("Mayor de edad")
else:
    print("Menor de edad")
```

**Rust**
```rust
fn main() {
    let edad = 17;

    if edad >= 18 {
        println!("Mayor de edad");
    } else {
        println!("Menor de edad");
    }
}
```

**Responde:**
- Python usa `:` y sangría para marcar el bloque del `if`. ¿Qué usa Rust?
{
- ¿Qué símbolo aparece al final de cada instrucción en Rust y no en Python?
  }
- Cambia la edad a 20 en los dos y ejecuta. ¿Funcionan igual?
si
---

## Ejercicio 5. Ciclo `for`

**Python**
```python
for i in range(1, 4):
    print("Vuelta", i)
```

**Rust**
```rust
fn main() {
    for i in 1..4 {
        println!("Vuelta {}", i);
    }
}
```

**Responde:**
- ¿Qué escribe Rust en lugar de `range(1, 4)`?
for i in 1.4
- ¿Cuál es el último número que se imprime en cada lenguaje?
el ultimo es el 3
- En Rust, ¿para qué sirven las llaves `{}` dentro de `"Vuelta {}"`?
para saber donde poner un valor 
---

## Ejercicio 6. Ciclo `while`

**Python**
```python
contador = 3

while contador > 0:
    print("Cuenta:", contador)
    contador = contador - 1

print("¡Despegue!")
```

**Rust**
```rust
fn main() {
    let mut contador = 3;

    while contador > 0 {
        println!("Cuenta: {}", contador);
        contador = contador - 1;
    }

    println!("¡Despegue!");
}
```

**Responde:**
- ¿Por qué aquí la variable lleva `mut`? (relaciónalo con el ejercicio 2)
para que el contador lo cambie
- Escribe dos diferencias con la versión de Python.
phyton no uso funciones, el print cambio en rust
---

## Ejercicio 7. Recorrer una lista

**Python**
```python
alumnos = ["Ana", "Luis", "Marta"]

for alumno in alumnos:
    print(alumno)
```

**Rust**
```rust
fn main() {
    let alumnos = ["Ana", "Luis", "Marta"];

    for alumno in alumnos {
        println!("{}", alumno);
    }
}
```

**Responde:**
- ¿Qué tan parecidos son los dos programas? ¿Qué cambia?
en rust usa funciones para declarar y python no lo necesita2
- Agrega un cuarto nombre en los dos y ejecuta.
Ana
Luis
Marta
Leo


---

## Ejercicio 8. Funciones

**Python**
```python
def saludar(nombre):
    print("Hola,", nombre)

saludar("Ana")
saludar("Luis")
```

**Rust**
```rust
fn saludar(nombre: &str) {
    println!("Hola, {}", nombre);
}

fn main() {
    saludar("Ana");
    saludar("Luis");
}
```

**Responde:**
- ¿Qué palabra usa cada lenguaje para crear una función?
python def y  rust fn
- En Rust, después de `nombre` aparece `: &str`. ¿Qué crees que indica? (pista: en Python nunca escribimos el tipo de dato)
str es texto

---

## Investigación

Ahora que ya viste el código, investiga y responde **con tus palabras**, sin copiar y pegar. Anota la fuente de cada respuesta.

**Fuentes recomendadas:**
- Página oficial de Rust: https://www.rust-lang.org/es
- Página oficial de Python: https://www.python.org
- Puedes usar otras fuentes confiables (documentación, artículos de empresas, noticias de tecnología).

 I1. ¿Qué es Rust?
- ¿Quién lo creó, en qué organización y en qué año salió su versión 1.0?
-Creado inicialmente por Graydon Hoare en Mozilla; versión 1.0 lanzada en mayo de 2015
- ¿Qué problema querían resolver sus creadores?
-Permitir programación rápida y cercana al hardware sin errores

### I2. ¿En qué se usa Rust?
- Menciona **tres empresas o proyectos reales** que usan Rust y para qué lo usan
-Cloudflare en servicios de red y seguridad, Discord servicios de baja latencia y kernel de Linux / Android componentes del sistema
- ¿En qué tipo de programas se usa más: páginas web, sistemas operativos, videojuegos, inteligencia artificial, otros?
-Sistemas operativos, infraestructura/servicios web de alto rendimiento y herramientas de sistema.

### I3. ¿Rust es más rápido que Python?
- ¿Cuál de los dos ejecuta los programas más rápido? 
-Rust.
- ¿Por qué? Relaciónalo con lo que vimos en clase: **compilado contra interpretado**.
-**:** Rust se compila a código máquina antes de ejecutarse; Python se ejecuta mediante un intérprete/máquina virtual durante la ejecución, con mayor sobrecarga.
- Si Rust es más rápido, ¿por qué Python se usa tanto? Da dos razones.
- sencilla para prototipos y automatización; amplio ecosistema de librerías

### I4. Seguridad de memoria
- ¿Por qué se dice que Rust es un lenguaje «seguro con la memoria»? Explícalo en máximo cinco líneas.
-Rust verifica en tiempo de compilación la propiedad y el préstamo de los datos para impedir accesos inválidos o memoria liberada sin usar un recolector de basura en ejecución; si detecta un riesgo, impide la compilación.

### I5. Clasificación
Completa con los cuatro criterios que vimos en clase:

| Criterio                                        | Python                                      | Rust                                  |
| ----------------------------------------------- | ------------------------------------------- | ------------------------------------- |
| Nivel de abstracción                            | alto                                        | medio                                 |
| Traducción (compilado / interpretado / híbrido) | interpretado                                | compilado                             |
| Paradigma                                       | Multiparadigma                              | Multiparadigma                        |
| Propósito de uso                                | Propósito general, scripts, web, IA y datos | Sistemas, alto rendimiento, red y CLI |

---

## Tabla final de diferencias

Con lo que observaste en los 8 ejercicios, completa:

| Aspecto                                    | Python                                           | Rust                                   |
| ------------------------------------------ | ------------------------------------------------ | -------------------------------------- |
| Cómo se marca un bloque (if, for, función) | `:` y sangría                                    | Llaves {}                              |
| Qué va al final de cada instrucción        | Salto de línea                                   | Punto y coma `;`                       |
| Cómo se crea una variable                  | Asignación directa (`x = ...`)                   | `let` o `let mut`                      |
| Si una variable se puede cambiar           | Sí, por defecto                                  | Solo con `mut`                         |
| Cómo se imprime en pantalla                | print(...)                                       | `println!(...)` / `print!(...)`        |
| Si se escribe el tipo de dato              | Tipado dinámico (opcional anotar)                | Tipado estático (inferido o explícito) |
| Dónde empieza el programa                  | Flujo del archivo (o entrada principal definida) | Función `fn main()`                    |

**Conclusión:** en un párrafo, ¿cuál de los dos te pareció más fácil de leer y por qué?
Python resulta es más sencillo  a primera vista, sin llaves ni punto y coma. Rust exige más convenciones explícitas, pero hace visibles desde el código la mutabilidad y los tipos de datos.

---

## Rúbrica

| Parte                    | Puntos           |                                                                   |
| ------------------------ | ---------------- | ----------------------------------------------------------------- |
| Ejercicios 1 a 8         | 4 (0.5 cada uno) | Capturas de la salida en los dos lenguajes y respuestas completas |
| Investigación I1 a I5    | 4                | Respuestas correctas, con tus palabras y con fuente               |
| Tabla final y conclusión | 2                | Las 7 filas correctas y una conclusión con argumentos             |
| **Total**                | **10**           |                                                                   |

a