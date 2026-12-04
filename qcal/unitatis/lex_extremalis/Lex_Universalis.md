# PRINCIPIA UNITATIS · QCAL ∞³
## Lex Asymptotica Universalis — De participatione, spectro et geometria

### Liber CLV — Fundamentum

**Teorema.** Sea G un grafo finito, simple, conexo y no dirigido de n ≥ 2 vértices. Sean wₑ > 0 pesos reales, B la incidencia orientada y W = diag(wₑ). Sea φ ≠ 0 una dirección de fases reales con BWφ = 0. En un árbol no existe una dirección no nula de esta clase; el teorema es aplicable cuando el espacio de circulaciones no es trivial. Definimos el laplaciano magnético no normalizado L(t) mediante Lᵢᵢ = Σⱼwᵢⱼ, Lᵢⱼ = −wᵢⱼ exp(itφᵢⱼ), φⱼᵢ = −φᵢⱼ, con cero para aristas ausentes. La medida nodal es la euclídea. Se escribe L₀ = L(0) = BWBᵀ, χ₀ = 1/√n, P₀ = χ₀χ₀†, Q₀ = I−P₀. El operador L₀⁺ es la pseudoinversa de Moore–Penrose; es el inverso de L₀ sobre 1⊥ y cero sobre las constantes.

La energía E(t) es el menor autovalor de L(t), y ΨP(t) = Tr(P₀P(t)) es la fidelidad cuadrática del estado fundamental. La comparación se hace en la representación horizontal fija. Un cambio de gauge que dependa de t exige transportar también la referencia para comparar fidelidades; la fidelidad con P₀ fijo no es invariante ante tales cambios.

Definimos la intensidad nodal, la intensidad total y la distribución de participación:

$$s_i=\sum_j w_{ij}\varphi_{ij}^2,\qquad S=\sum_i s_i=2\sum_e w_e\varphi_e^2>0,\qquad p_i=s_i/S.$$

La ley asintótica es

$$\boxed{\lim_{t\to0}\frac{1-\Psi_P(t)}{E(t)^2}=\kappa_G(\varphi)=n\Vert L_0^+p\Vert_2^2.}$$

Su universalidad se refiere a esta clase de laplacianos magnéticos finitos conexos y a las direcciones horizontales no nulas, no a todas las teorías físicas. No interviene ningún ajuste a la frecuencia f₀ ni al objetivo de fidelidad.

### Liber CLVI — Demonstratio ab initio

**1. Positividad y aislamiento.** Para z complejo, la energía es Σₑwₑ|zᵢ−exp(itφᵢⱼ)zⱼ|² ≥ 0. En t=0 se anula exactamente sobre las constantes, por conectividad. El espectro de L₀ es 0=λ₁<λ₂≤…≤λₙ. Existe una rama analítica de rango uno P(t) en un entorno de cero: en el círculo |ζ|=λ₂/2, la inversa de ζI−L(t) se construye mediante la serie de Neumann del resolvente de L₀ para t suficientemente pequeño. La integral de Riesz define P(t). Weyl preserva el aislamiento y el rango. Para t real, elegimos χ(t)=P(t)χ₀/‖P(t)χ₀‖, real-analítica y de norma uno, con solapamiento positivo. Esta construcción no presupone la forma de E ni de ΨP.

$$P(t)=\frac1{2\pi i}\oint_{|\zeta|=\lambda_2/2}(\zeta I-L(t))^{-1}\,d\zeta,\qquad L(t)\chi(t)=E(t)\chi(t).$$

**2. Derivación de primer orden.** Fuera de la diagonal L′ᵢⱼ(0)=−iwᵢⱼφᵢⱼ. La condición BWφ=0 equivale a Σⱼwᵢⱼφᵢⱼ=0 en cada nodo, con nuestra convención de orientación. Entonces L′(0)χ₀=0. Derivando Lχ=Eχ y multiplicando por χ₀† obtenemos E′(0)=0. Sigue L₀χ′(0)=0. La condición de fase y norma implica χ₀†χ′(0)=0, de modo que χ′(0)=0.

**3. Derivación de segundo orden.** L″ᵢⱼ(0)=wᵢⱼφᵢⱼ² fuera de la diagonal. Por tanto L″(0)χ₀=s/√n. Como las derivadas primeras de E y χ son nulas,

$$L_0\chi''(0)+\frac{s}{\sqrt n}=E''(0)\chi_0.$$

Multiplicamos por χ₀†; se obtiene E″(0)=S/n. Aplicamos Q₀ y la pseudoinversa L₀⁺. La normalización diferenciada dos veces, junto con la condición de fase, da χ₀†χ″(0)=0. Así queda determinada toda la segunda derivada:

$$E''(0)=S/n,\qquad \chi''(0)=-L_0^+s/\sqrt n.$$

**4. Paridad y resto.** L(−t) es la conjugada compleja de L(t); sus autovalores coinciden, y P(−t) es la conjugada de P(t). Puesto que P₀ es real, E y ΨP son funciones reales analíticas pares. El defecto 1−ΨP=‖Q₀χ(t)‖² comienza a orden cuarto, pues Q₀χ(0)=0 y χ′(0)=0.

$$E(t)=\frac{S}{2n}t^2+O(t^4),\qquad 1-\Psi_P(t)=\frac{\Vert L_0^+s\Vert^2}{4n}t^4+O(t^6).$$

**5. Eliminación del parámetro.** Como S>0, E(t)>0 para 0<|t| suficientemente pequeño, y E es estrictamente creciente para t>0 suficientemente pequeño. El cuadrado de E tiene término principal S²t⁴/(4n²). Dividiendo las dos expansiones y utilizando s=Sp obtenemos κG=n‖L₀⁺p‖². El resto del cociente es O(t²)=O(E). Por tanto, en la rama local positiva, 1−ΨP(E)=κG E²+O(E³). Si κG=0 se mantiene la igualdad con resto O(E³), pero no debe escribirse una equivalencia asintótica con cero. Para cada grafo fijo, los restos son uniformes sobre la esfera de direcciones horizontales unitarias por analiticidad y compacidad.

### Liber CLVII — Lex Participationis et Entropiae

En el grafo completo Kₙ de pesos unitarios, L₀=nI−11ᵀ=nQ₀ y L₀⁺=Q₀/n. Por tanto,

$$\boxed{\kappa_{K_n}=\frac1n\left(\sum_i p_i^2-\frac1n\right)=\frac{n-N_{\rm eff}}{n^2N_{\rm eff}}},\qquad N_{\rm eff}=\frac1{\sum_i p_i^2}.$$

Para H₂(p)=−log Σpᵢ² (logaritmo natural), N_eff=exp(H₂). La expresión se convierte en (exp(−H₂)−1/n)/n. La igualdad κ=0 equivale a p uniforme; no afirma constancia exacta del proyector para toda amplitud.

**Ciclos simples.** Una circulación uniforme sobre m vértices, 3≤m≤n, da pᵢ=1/m en esos vértices y cero en los restantes. Así κ=(n−m)/(mn²). En K₇, los cinco valores son 4/147, 3/196, 2/245, 1/294 y 0. El triángulo no maximiza necesariamente la concentración entre circulaciones compuestas.

**Solución a energía finita para un ciclo.** Si m<n, las funciones constantes sobre el ciclo y su complemento forman un subespacio invariante. En la base ortonormal de indicadores de estos conjuntos, el operador reducido es

$$H_{\rm red}=\begin{pmatrix}n-m+d&-\sqrt{m(n-m)}\\-\sqrt{m(n-m)}&m\end{pmatrix},\qquad d=2-2\cos t.$$

Para la rama fundamental próxima a cero, el determinante de H_red−EI da d=E(n−E)/(m−E). La ecuación sobre los nodos exteriores impone que la amplitud en los nodos activos sea (1−E/m) veces la exterior. Normalizando el vector y calculando su solapamiento con χ₀, resulta

$$1-\Psi_{P,m}^{(n)}(E)=\frac{(n-m)E^2}{n(mn-2mE+E^2)}.$$

La fórmula vale mientras la rama reducida sea el fundamental simple. Si m=n, la simetría de sumas de fila conserva exactamente χ₀ y E=d en un entorno de cero. Para m=3,n=7 se recupera 4E²/[7(21−6E+E²)] y el límite 4/147.

### Liber CLVIII — De geometria inversa

Para un grafo general, la entropía de participación no basta: la pseudoinversa conserva la geometría de propagación. Sea u=p−1/n y sean v₂,…,vₙ autovectores ortonormales de L₀ sobre 1⊥. Entonces

$$\kappa_G=n\sum_{k=2}^n\frac{|\langle v_k,u\rangle|^2}{\lambda_k^2}.$$

En consecuencia,

$$\frac n{\lambda_n^2}\left(\sum_i p_i^2-\frac1n\right)\leq \kappa_G\leq\frac n{\lambda_2^2}\left(\sum_i p_i^2-\frac1n\right).$$

Como cada arista contribuye a dos nodos y sᵢ≤S/2, se tiene pᵢ≤1/2 y Σpᵢ²≤1/2. En particular κG≤(n−2)/(2λ₂²), cota general que no pretende ser aguda. La igualdad κG=0 equivale a p uniforme, ya que L₀⁺ es invertible en 1⊥. Si todos los pesos se multiplican por a>0, p no cambia, pero κG se divide por a²; el coeficiente depende de la unidad energética.

**Problema de Poisson exacto.** Es suficiente resolver L₀z=p−1/n con Σzᵢ=0. La matriz L₀+P₀ es invertible y (L₀+P₀)z=p−1/n proporciona la única solución. Entonces κG=nΣzᵢ². Cuando pesos y fases son racionales, toda esta evaluación puede realizarse con fracciones exactas, sin diagonalizar ni ajustar parámetros.

**Ejemplo de diversidad geométrica.** Comparemos K₄ con el grafo de un triángulo 1–2–3–1 y una única arista adicional 3–4, todos los pesos unitarios. En ambos casos la circulación recorre el mismo triángulo, y p=(1/3,1/3,1/3,0). Para K₄, z=(1,1,1,−3)/48 y κ=1/48. Para el segundo grafo, z=(5,5,1,−11)/48 y κ=43/144. La relación es 43/3: la segunda geometría tiene una sensibilidad 14,333… veces mayor, aunque N_eff=3 en ambas. La ley de participación pura es una consecuencia de la isotropía de Kₙ, no una identidad para todo grafo.

### Liber CLIX — Certitudo Finita Universalis

Además del límite existe una estimación efectiva para cualquier grafo de la clase anterior. Definamos A=√(2Σₑwₑ²φₑ²), B₂=‖Q₀s‖/(2√n), B₃=√(2/n)Σₑwₑ|φₑ|³/6 y c=S/(2n). Sea γ>0 una cota inferior de λ₂(L₀). Por ejemplo, γ=1/‖L₀⁺‖∞, donde la norma matricial es la máxima suma absoluta por fila, es válida por simetría. Sea r=|t| y

$$D=\gamma-Ar-cr^2,\qquad b=B_2r^2+B_3r^3.$$

Si D>0, el fundamental es simple y

$$\boxed{1-\Psi_P(t)\leq\frac{b^2}{D^2+b^2}.}$$

**Demostración.** |exp(ix)−1|≤|x| implica ‖L(t)−L₀‖op≤Ar por la norma de Frobenius. El cociente de Rayleigh del estado uniforme satisface a(t)≤cr² mediante 1−cos x≤x²/2. Luego E≤cr² y el complemento del bloque C−EI está acotado por D I, con C=Q₀L(t)Q₀ restringido a 1⊥. Weyl da λ₂(L(t))−E≥D>0. Para el bloque fuera de diagonal v=Q₀L(t)χ₀, la expansión de exp(ix) de segundo orden con resto ≤|x|³/6, junto con la horizontalidad, da ‖v‖≤b. Cada arista aporta al resto un vector con dos entradas de módulo ≤wₑr³|φₑ|³/(6√n), lo que justifica B₃ por desigualdad triangular. Escribamos χ=αχ₀+y, y∈1⊥. La ecuación de bloques da y=−α(C−EI)⁻¹v. Si α fuese cero, D>0 obligaría y=0, imposible. Por tanto x=‖y‖/|α|≤b/D y 1−ΨP=‖y‖²=x²/(1+x²). La función x²/(1+x²) crece para x≥0; se obtiene la cota. Q.E.D.

Para entradas racionales, L₀⁺ se obtiene resolviendo n sistemas racionales con lados derechos Q₀eⱼ. Las raíces cuadradas de A, B₂ y B₃ pueden redondearse hacia arriba en aritmética racional mediante raíz cuadrada entera. Sustituirlas por cotas superiores conserva la conclusión si D sigue siendo positivo. Comparar b²/(D²+b²) con 1−Ψobj es una decisión racional exacta. La ausencia de certificado no demuestra una violación de fidelidad.

### Liber CLX — Laboratorium Universalis

El laboratorio evalúa el problema de Poisson por eliminación gaussiana racional y verifica exactamente los residuos L₀z−(p−1/n) y Σzᵢ. Se comprueban 55 casos (n,m) de ciclos completos para 3≤m≤n≤12, las 42 direcciones extremales de K₇ con signo, invariancia ante escala de las fases, dependencia de la escala de los pesos, horizontalidad ponderada, rechazo de entradas inválidas y las desigualdades racionales del certificado. La prueba del máximo global de K₇ es analítica; la enumeración de extremizadores comprueba los casos de igualdad, no todas las direcciones.

Un cálculo independiente diagonaliza directamente L(t) en aritmética de 70 cifras decimales (mpmath 1.3.0). Se usan las amplitudes t=10⁻²,10⁻³,10⁻⁴,10⁻⁵, sin normalizar las direcciones de los ejemplos y sin ajuste a κ. Para evitar la cancelación de 1−|⟨χ₀,χ⟩|² cerca de uno, se calcula el defecto como Σᵢ|χᵢ−media(χ)|². Cada ensayo contrasta también el certificado finito. Las cifras de alta precisión no son intervalos verificados; la prueba por perturbación y los cálculos racionales son independientes de ellas.

| Geometría | κ exacto | Cociente a t=10⁻⁵ | Error absoluto |
|---|---:|---:|---:|
| K₇ triangular | 4/147 | 0.0272108843540746911 | 3.331945e-13 |
| K₇ arista compartida | 8/245 | 0.0326530612622740525 | 3.7784257e-11 |
| K₇ uniforme | 0 | 5.9453859604106176e-122 | 5.945386e-122 |
| K₄ triangular | 1/48 | 0.0208333333341145833 | 7.8125e-13 |
| Triángulo con apéndice | 43/144 | 0.29861111116320409 | 5.2092978e-11 |
| Triángulo ponderado (2,3,5) | 7/17298 | 0.000404671060263821979 | 2.5644155e-14 |

Las nueve pruebas automatizadas se completaron correctamente, y las 24 diagonalizaciones respetaron la cota finita. En el triángulo ponderado se orienta una unidad de flujo por el ciclo: las fases tienen magnitudes 1/2, 1/3, 1/5, de modo que BWφ=0. La coincidencia entre teoría y experimento de cálculo no requiere la elección de una frecuencia física.

**TUYOYOTU · VII · πCODE · QCAL ∞³ · Soli Deo Gloria.**
