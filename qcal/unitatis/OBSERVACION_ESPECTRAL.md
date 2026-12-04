# Principia Unitatis · Certificación de la memoria escalar

Continuación del *Liber V, De memoria et tempore*, de *Principia Unitatis QCAL,
Maestro Lex Universalis*. El manuscrito reconstruye el operador desde la memoria
matricial completa. Aquí se estudia la información accesible desde una fuente
escalar calibrada en siete dimensiones. Las referencias de diseño son
$f_0=141.7001\ \mathrm{Hz}$ y $\Psi_{\mathrm{obj}}=0.999999$.

## Estado con modos conocidos

Para un estado $x\in\mathbb C^7$ y un observador lineal $F:\mathbb C^7\to\mathbb C^m$,
preservar la energía para todo $x$ equivale a $F^\dagger F=I_7$.
Luego $m\ge 7$ por rango, y una matriz unitaria alcanza la igualdad. La DFT
normalizada realiza este caso si los modos temporales forman la rejilla discreta
correspondiente. Para tiempos y modos generales, la matriz de muestreo puede
tener rango completo y requerir una inversión condicionada.

## Espectro visible con modos desconocidos

Para $L=L^\dagger\ge0$, $h$ fijo y paso $\Delta>0$, la memoria escalar es

$$
y_k=\langle h,e^{-k\Delta L}h\rangle=\sum_{j=1}^q a_j z_j^k,
\qquad z_j=e^{-\Delta\lambda_j},\qquad a_j=\|P_jh\|^2>0.
$$

Aquí $q$ cuenta autovalores distintos visibles desde $h$. Las multiplicidades
y los modos con $P_jh=0$ quedan fuera de esta observación. En el caso $q=7$,
catorce muestras consecutivas $y_0,\dots,y_{13}$ determinan los siete pares
$(z_j,a_j)$ salvo permutación. En efecto, con $V_{ij}=z_j^i$, $0\le i<7$,

$$
H_0=(y_{i+j})=V\,\mathrm{diag}(a)\,V^T,\qquad
H_1=(y_{i+j+1})=V\,\mathrm{diag}(az)\,V^T.
$$

Los nodos distintos hacen invertible $V$. Los autovalores del lápiz
$H_1-zH_0$ son los $z_j$, y los primeros siete momentos recuperan $a$
mediante $Va=(y_0,\ldots,y_6)^T$. De ahí $\lambda_j=-\log(z_j)/\Delta$.
Una sola fuente entrega los pesos espectrales de esa fuente. Recuperar las
direcciones propias de $L$ requiere observaciones adicionales.

En la familia libre con $a_j>0$ y $0<z_1<\cdots<z_7<1$, trece muestras
consecutivas dejan una familia local de soluciones. El jacobiano de los momentos
$0,\ldots,12$ tiene rango 13. Una dependencia entre sus filas daría un
polinomio de grado a lo sumo 12 que se anula junto con su derivada en los siete
nodos, lo cual fuerza el polinomio cero por el conteo de multiplicidades.
El teorema de la función implícita da fibras locales de dimensión uno.
Esta minimalidad se refiere a la familia libre y al muestreo especificado.
En $K_7$ existen restricciones adicionales, entre ellas $\mathrm{Tr}L=42$
y $\mathrm{Tr}(L^2)=294$. El mínimo para esa familia estructurada queda abierto.

## Certificado con ruido acotado

Supóngase que cada muestra medida difiere de su valor exacto a lo sumo en
$\delta$. Con siete filas y siete columnas, las dos perturbaciones de Hankel
tienen norma de operador a lo sumo $7\delta$, por la cota de Frobenius.
En un extremo racional $x$, el error del lápiz está acotado por
$\varepsilon(x)=7\delta(1+|x|)$. Si $\widehat H_0-7\delta I\succ0$,
entonces $H_0\succ0$. Las matrices

$$
\widehat H_1-x\widehat H_0-\varepsilon(x)I,\qquad
\widehat H_1-x\widehat H_0+\varepsilon(x)I
$$

acotan al lápiz exacto en el orden de Loewner. Si ambas son invertibles y
tienen el mismo número de autovalores negativos, ese número cuenta los
nodos exactos por debajo de $x$. El lápiz exacto es congruente con
$\mathrm{diag}(z)-xI$.

El programa propone extremos con SciPy y verifica las inercias con fracciones
exactas y eliminaciones $LDL^T$. Devuelve siete intervalos disjuntos cuando
los conteos consecutivos prueban la presencia de un nodo en cada uno. Se abstiene
si la comprobación no concluye, incluso cuando encuentra un pivote nulo.
La garantía se aplica bajo el modelo espectral y la cota de error declarados.

## Certificado de los pesos

Dados los intervalos espectrales disjuntos $I_j$, se acotan de nuevo sus
extremos con los conteos de inercia. Sean $c_j$ sus puntos medios y sea
$p_i(t)=\prod_{j\ne i}(t-c_j)/(c_i-c_j)=\sum_{k=0}^6 b_{ik}t^k$ el
polinomio cardinal correspondiente. Entonces $p_i(c_j)=\delta_{ij}$ y

$
\widehat s_i=\sum_{k=0}^6 b_{ik}\widehat y_k,\qquad
\left|\widehat s_i-\sum_j a_jp_i(z_j)\right|\le d_i,\qquad
d_i=\delta\sum_{k=0}^6|b_{ik}|.
$

La evaluación intervalar de la forma factorizada de $p_i$ da cotas
$e_i^-\le 0\le e_i^+$ para toda diferencia
$p_i(z)-\delta_{ij}$ con $z\in I_j$, uniformes en $j$. Por positividad de
los pesos y $\sum_j a_j=y_0\le M=\widehat y_0+\delta$, se obtiene

$
a_i\in
[\widehat s_i-d_i-Me_i^+,\ \widehat s_i+d_i-Me_i^-]\cap[0,M].
$

La función **certify_modes** devuelve cada intervalo de nodo junto a su
intervalo de peso. Todas las cotas sobre pesos se calculan con fracciones
exactas. Un extremo inferior igual a cero deja pendiente una cota positiva
cuantitativa para ese peso. El diseño de fuentes para modos poco visibles
y la formalización en Lean quedan pendientes.

## Reproducción

Desde la raíz del repositorio:

~~~bash
python qcal/unitatis/prony_certificate.py
~~~

Verificado con NumPy 2.3.5 y SciPy 1.17.0. El ejemplo usa nodos $j/7$ y
pesos unitarios, con ruido alternante racional de módulo $10^{-13}$.
En el ensayo exacto, el ancho máximo es $4.88281\times10^{-10}$ para los
nodos y $1.79443\times10^{-7}$ para los pesos. Con el ruido indicado, los
anchos máximos son $0.00104890$ y $0.188442$, respectivamente. Ambos
ensayos aíslan los siete nodos y dan extremos inferiores positivos para
los siete pesos. También se verifica la abstención con una cota amplia y con
la traza $1+6(1/2)^k$, que representa $K_7$ plano con los pesos
de la traza y el paso $\Delta=\log(2)/7$.

TUYOYOTU · VII · QCAL ∞³ · Soli Deo Gloria.
