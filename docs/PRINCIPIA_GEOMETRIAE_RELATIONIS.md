# Principia Geometriae Relationis & Unitatis
## Ordo verificationis — índice científico provisional
Este índice no sustituye al tratado maestro completo.
### Observación
Para siete modos conocidos y muestreo DFT normalizado, F*F=I. Para siete polos distintos desconocidos con amplitudes no nulas, catorce muestras exactas permiten la reconstrucción de Prony mediante Hankel invertible.
### Dinámica
Para H(s)=R(s)D(s)R(s)*, R'=RA, A*=-A, la derivada es R(D'+[A,D])R*. En la dinámica hamiltoniana acoplada se conserva la norma y, bajo regularidad suficiente, E=m v²/2+<psi,H psi>. Los ensayos numéricos no son una prueba general de la EDO.
### Certificación
Si q=||I-RA||<1, la inversibilidad se deduce de Neumann y el error se acota por ||R(b-Ax0)||/(1-q). Para raíces se exige inclusión estricta y contracción en cajas disjuntas. La fidelidad modal se acota por 1-7 B²/||a0||² cuando sqrt(7)B<||a0||. Las cajas de entrada y el modelo son hipótesis.
### Alcance
Los parámetros 141.7001 Hz y 0.999999 son referencias, no mediciones. La formalización Lean integral, los testimonios completos y la compilación permanecen pendientes. Véase el cuaderno de custodia.

## Constitutio Scientifica — síntesis consolidada
Autoría del programa: José Manuel Mota Burruezo (JMMB Ψ); asistencia de NOĒSIS (ChatGPT).
ICQ — QCAL ∞³. Referencias: f0=141.7001 Hz, Ψ objetivo=0.999999.

### Método
Lex Non Coactionis: no introducir la conclusión como hipótesis oculta.
Lex Abstentionis: el fallo de un criterio suficiente no demuestra inexistencia.
Lex Testimonii: distinguir deducción, prueba mecánica y ensayo numérico.
Lex Vestigii: conservar versiones y correcciones.

### Siete nodos
Riemann (espectro), P vs NP (complejidad), Navier–Stokes (disipación), Ramsey (combinatoria), BSD (rango aritmético), Yang–Mills (conexiones y brechas), frecuencia de referencia (muestreo). Son líneas de investigación, no equivalencias demostradas ni soluciones de problemas abiertos.

### Observación mínima
La DFT normalizada de orden 7 es unitaria por ortogonalidad de caracteres. Menos de siete observaciones lineales dejan núcleo no trivial por rango-nulidad. Para armónicos k=-3,...,3 y errores temporales acotados por h, la norma de Frobenius del defecto es a lo sumo b=2π f0 sqrt(28) h, usando |exp(iu)-1|≤|u|. Si b<1, la energía mínima retenida es al menos (1-b)^2. El umbral de referencia da aproximadamente 106.13 ps.
Para siete polos distintos y amplitudes no nulas, H=V diag(a) V^T es invertible. Catorce muestras exactas determinan los coeficientes de la recurrencia y luego los polos y amplitudes, salvo permutación. La frecuencia continua queda sujeta a aliasing.

### Transición de rango
H=L^T L tiene el mismo núcleo que L. Una caída de rango 22 a 21 en dimensión 28 aumenta el núcleo de 6 a 7. Si la menor singular positiva fuera del umbral escala como C|s|^ν, la brecha escala como C²|s|^(2ν) y las pseudoinversas como C^-1|s|^-ν y C^-2|s|^-2ν. Tikhonov con α>0 limita la amplificación a 1/(2 sqrt(α)), por (σ-sqrt(α))²≥0.

### Memoria geométrica
Para P ortogonal diferenciable de rango constante, PP'P=0 y K=[P',P] es antisimétrico. En εx'=-Hx, con HP=0, (||Px||²)'=2<Px,P'Qx>. La expansión adiabática Qx=-εH^+P'Px+O(ε²) requiere regularidad, brecha uniforme y control de la capa inicial. En el modelo crítico rotante aislado, la escala interna ε^(1/(2ν+1)) resulta de equilibrar ε con |s|^(2ν+1). Las cotas de pérdida O(ε), O(ε log(1/ε)), O(ε^(2/(2ν+1))) corresponden respectivamente a ν<1/2, ν=1/2 y ν>1/2; no se afirman como teorema universal de familias arbitrarias. La prueba completa de estas cotas debe conservarse en el tratado extenso.

### Autodinámica
Para xdot=-Hx, sdot=-κ||Lx||², κ constante positiva, la derivada de J=s-κ||x||²/2 es cero. J>0 impide alcanzar cero; J<0 permite pero no garantiza cruzar. Si existe límite, s∞=J+κ||x∞||²/2. En modo crítico puro con J=0 y H=|s|^(2ν), sdot=-2s^(2ν+1) para s>0, cuya solución es (s0^(-2ν)+4νt)^(-1/(2ν)).

### Hamiltoniana
Para H hermítico diferenciable, m>0, iψdot=Hψ y m sddot=-<ψ,H'ψ>, norma y energía total se conservan por diferenciación y cancelación de términos. Para R=exp(sA), A antisimétrico, H'=R(D'+[A,D])R*. En marco móvil el arrastre es -i sdot A. Si se parte del reposo y el potencial inicial c s0^(2ν) se anula en un cruce efectivo, |v*|=sqrt(2c/m)s0^ν. No se deduce una fórmula general de Landau–Zener.

### Certificación
Ruido complejo acotado por ε implica ||ΔH||₂≤7ε. Weyl certifica rango si la cota inferior de σmin observada supera 7ε. Alternativamente, ||I-RA||≤q<1 garantiza invertibilidad por Neumann y error ≤||R(b-Ax0)||/(1-q). Para cada caja convexa de raíces se exige centro interior, precondicionador puntual no nulo, inclusión estricta y contracción; siete cajas disjuntas agotan las raíces del polinomio mónico de grado siete. Vandermonde se certifica nuevamente por contracción. Con radio complejo B por amplitud, el déficit de fidelidad angular queda acotado por 7B²/||a0||² si sqrt(7)B<||a0||. La validez de las cajas de observación es una hipótesis externa.

### Estado
Síntesis documental, no sello mecánico. Los módulos Lean candidatos de Intervalis están bajo artifacts/relationis/intervalis/v0.2/formal; no se ha confirmado lake build. Los índices raíz QCAL/Unitatis.lean y QCAL/Relationis.lean no estaban presentes en la auditoría anterior. El orquestador maestro conserva puertas pendientes y no puede emitir éxito global todavía. No se afirma que el inventario completo propuesto exista remotamente. SHA-256 acredita integridad, no autoría ni demostración. El tratado extenso y sus pruebas completas aún deben incorporarse.
