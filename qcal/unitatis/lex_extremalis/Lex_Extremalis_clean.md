# Lex Extremalis Participationis

## Liber CLXI — Theorema maximae concentrationis

Para el grafo completo $K_7$ de pesos unitarios, toda circulación horizontal no nula satisface

$$0\leq \kappa(\varphi)\leq \frac8{245},\qquad \frac{35}{13}\leq N_{\rm eff}\leq7.$$

La igualdad superior ocurre exactamente, salvo escala no nula y permutación de vértices, en la suma de cinco triángulos orientados coherentemente sobre una arista común. La igualdad inferior equivale a intensidades nodales uniformes. En la esfera unitaria de circulaciones hay 42 direcciones extremales con signo y la imagen de $\kappa$ es el intervalo entero $[0,8/245]$.

### 1. Reducción a proyectores de rango dos

Representemos las fases por una matriz antisimétrica real $T$, con $T_{ij}=\varphi_{ij}$ para $i<j$, $T_{ji}=-T_{ij}$ y diagonal nula. La horizontalidad implica $T\mathbf1=0$. El espacio $H=\mathbf1^\perp$ tiene dimensión seis y es invariante bajo $T$. La norma de arista satisface $\|\varphi\|^2=\|T\|_F^2/2$.

La forma normal de una matriz antisimétrica real se obtiene escogiendo un autovector unitario $u$ de $TT^\top=-T^2$ con autovalor positivo $\sigma^2$, y poniendo $v=-Tu/\sigma$. Los dos vectores son ortonormales, $Tu=-\sigma v$, $Tv=\sigma u$, y su plano y complemento ortogonal son invariantes. Iterando sobre el complemento se obtiene

$$T=\sum_{\ell}\sigma_\ell(u_\ell v_\ell^\top-v_\ell u_\ell^\top),\qquad TT^\top=\sum_\ell\sigma_\ell^2 R_\ell,$$

con $R_\ell=u_\ell u_\ell^\top+v_\ell v_\ell^\top$ proyectores ortogonales de rango dos en $H$ y planos mutuamente ortogonales. Todas las $\sigma_\ell$ que se conservan son positivas. Como $s_i=(TT^\top)_{ii}$ y $\sum_i s_i=2\sum_\ell\sigma_\ell^2$,

$$p_i=\sum_\ell a_\ell (R_\ell)_{ii}/2,\qquad a_\ell=\frac{\sigma_\ell^2}{\sum_k\sigma_k^2}.$$

Por convexidad de la norma cuadrática, $\sum_i p_i^2\leq\max_\ell\sum_i (R_\ell)_{ii}^2/4$. Recíprocamente, cada plano de dimensión dos en $H$ se realiza mediante $T=uv^\top-vu^\top$. Basta demostrar, por tanto, que para cualquier proyector ortogonal $R$ de rango dos con imagen en $H$,

$$\sum_{i=1}^7 R_{ii}^2\leq\frac{52}{35}.$$

### 2. Cota global: región alejada

Ordenemos $r_i=R_{ii}$ de forma decreciente. Como $0\leq R\leq Q_0$, se tiene $0\leq r_i\leq6/7$ y $\sum_i r_i=2$. Definimos $d=12/7-r_1-r_2\geq0$. Si $d\geq1/10$, el vector ordenado $r$ está mayorizado por

$$z=(6/7,53/70,27/70,0,0,0,0).$$

La primera suma parcial se acota por $6/7$, la segunda por $113/70$ y todas las restantes por 2. Para justificar la desigualdad cuadrática directamente, ponemos $A_k=\sum_{i=1}^k(z_i-r_i)\geq0$ y $A_7=0$. Una suma por partes da

$$\sum_i(z_i^2-r_i^2)=\sum_{k=1}^6 A_k[(z_k+r_k)-(z_{k+1}+r_{k+1})]\geq0,$$

porque ambos vectores están ordenados. De ahí

$$\sum_i r_i^2\leq \frac{3569}{2450}<\frac{52}{35},\qquad \frac{52}{35}-\frac{3569}{2450}=\frac{71}{2450}.$$

### 3. Cota global: región próxima

Supongamos $0\leq d\leq1/10$. Definimos $V_\star=\operatorname{span}(Q_0e_1,Q_0e_2)$, su proyector $P_\star$ y $J=Q_0-P_\star$. Entonces $J$ proyecta sobre el espacio $\{x:x_1=x_2=0,\ \sum_{i=3}^7x_i=0\}$. Sea $\tau=\operatorname{Tr}(RJ)$. El operador $D_\star=Q_0\operatorname{diag}(1,1,0,0,0,0,0)Q_0$ tiene imagen $V_\star$. Sus autovalores no nulos se obtienen del Gram de $Q_0e_1,Q_0e_2$:

$$\begin{pmatrix}6/7&-1/7\\-1/7&6/7\end{pmatrix},\qquad \operatorname{Spec}_{\ne0}(D_\star)=\{1,5/7\}.$$

Así $D_\star\geq(5/7)P_\star$ y, usando positividad de $I-R$,

$$d=\operatorname{Tr}((I-R)D_\star)\geq\frac57\operatorname{Tr}((I-R)P_\star)=\frac57\tau.$$

La última igualdad usa $\operatorname{Tr}R=2$ y $R=RQ_0$. En particular $\tau\leq7d/5$.

Sea $w=(1,1,1,1,1)^\top/\sqrt5$ en las cinco coordenadas exteriores, extendido por ceros. El bloque exterior del proyector admite la descomposición

$$R_{\rm ext}=a ww^\top+wb^\top+bw^\top+C,$$

con $b\perp w$, $C\geq0$, $Cw=0$, $a=w^\top Rw\leq w^\top Q_0w=2/7$ y $\operatorname{Tr}C=\tau$. Para una base ortonormal de las cuatro direcciones exteriores de suma cero, Cauchy–Schwarz de la forma positiva $R$ da $\|b\|^2\leq a\tau$ (también si $a=0$). La suma de la diagonal exterior es $2/7+d$. Si $\bar r_{\rm ext}=(2/7+d)/5$, la norma de las desviaciones de esa diagonal se acota por

$$\|r_{\rm ext}-\bar r_{\rm ext}\mathbf1_5\|_2\leq 2\|b\|/\sqrt5+\|\operatorname{diag}C-\tau\mathbf1_5/5\|_2.$$

Por positividad de $C$, la última norma es a lo sumo $\tau$. Usando las cotas de $a$ y $\tau$ obtenemos

$$\|r_{\rm ext}-\bar r_{\rm ext}\mathbf1_5\|_2\leq\sqrt{8d/25}+7d/5\leq(11/10)\sqrt d.$$

La última desigualdad se deduce de $\sqrt{8/25}<3/5$, $(7/5)\sqrt{1/10}<1/2$ y $0\leq d\leq1/10$. Por tanto

$$\sum_{i=3}^7 r_i^2\leq\frac{(2/7+d)^2}{5}+\frac{121}{100}d.$$

Si $a_i=6/7-r_i$ para $i=1,2$, entonces $a_i\geq0$, $a_1+a_2=d$ y $a_1^2+a_2^2\leq d^2$. De aquí

$$r_1^2+r_2^2\leq2(6/7)^2-(12/7)d+d^2.$$

Sumando las dos desigualdades:

$$\begin{aligned}\sum_i r_i^2&\leq\frac{52}{35}-\frac{39}{100}d+\frac65d^2\\&\leq\frac{52}{35}-\frac{27}{100}d\leq\frac{52}{35}.\end{aligned}$$

La última cota es estricta para $d>0$. La igualdad requiere $d=0$, luego $\tau=0$. Como $R$ y $P_\star$ tienen rango dos, la imagen de $R$ es exactamente $V_\star$. Recíprocamente, el proyector $P_\star$ tiene diagonal $(6/7,6/7,2/35,2/35,2/35,2/35,2/35)$ y suma de cuadrados $52/35$. Queda demostrada la cota global aguda.

### 4. Clasificación de la igualdad

El plano $V_\star$ se genera por $Q_0e_1,Q_0e_2$. Su bivector es proporcional a una circulación con $\varphi_{12}=5$, $\varphi_{1j}=-1$, $\varphi_{2j}=1$ para $j=3,\ldots,7$, y cero en las restantes aristas. La matriz satisface $T\mathbf1=0$. Las intensidades y la participación son

$$s=(30,30,2,2,2,2,2),\quad S=70,\quad p=(3/7,3/7,1/35,1/35,1/35,1/35,1/35).$$

Entonces $\sum_i p_i^2=13/35$ y $N_{\rm eff}=35/13$. La ley de participación entrega

$$\boxed{\kappa_{\max}=\frac17\left(\frac{13}{35}-\frac17\right)=\frac8{245}}.$$

La igualdad en la convexidad estricta de la norma cuadrática de una combinación de diagonales exige que todas las diagonales activas coincidan. Cada diagonal extremal determina sus dos vértices dominantes y el plano $V_\star$. No pueden existir dos planos activos ortogonales con esa misma diagonal. Por tanto el extremizador tiene rango dos, y su forma antisimétrica en ese plano es única salvo escala y orientación. Hay $\binom72=21$ elecciones de arista dominante, luego 42 direcciones unitarias con signo. El ciclo uniforme de siete nodos realiza $\kappa=0$. Como la esfera de circulaciones unitarias $S^{14}$ es conexa y $\kappa$ continua, su imagen es exactamente $[0,8/245]$.

## Liber CLXII — Certitudo Finita in K₇

El máximo anterior acota el coeficiente asintótico, no el cociente real a toda energía positiva. Para una garantía uniforme a radio finito, escribimos $r=\|\varphi\|_{\rm aristas}\leq1$, $B\varphi=0$, $L=L(\varphi)=L_0+V$ y $L_0=7Q_0$. La perturbación satisface $\|V\|\leq\|V\|_F\leq\sqrt2r$ por $|e^{ix}-1|\leq|x|$. En la descomposición $\mathbb C\chi_0\oplus H$ escribimos

$$L=\begin{pmatrix}a&b^\dagger\\b&C\end{pmatrix},\qquad a=\frac27\sum_e(1-\cos\varphi_e)\leq r^2/7.$$

Por Rayleigh $E\leq a$ y por Weyl el fundamental es simple; en el complemento, $C-EI\geq D(r)I$, con $D(r)=7-\sqrt2r-r^2/7>0$. La expansión de la exponencial, con resto integral $|R_3(x)|\leq |x|^3/6$, da $b=Q_0s/(2\sqrt7)+r_3$ por horizontalidad. Cada arista aporta al resto un vector con dos entradas acotadas por $|\varphi_e|^3/(6\sqrt7)$. Por tanto $\|r_3\|\leq\sqrt{2/7}r^3/6$. La desigualdad extremal implica

$$\|Q_0s\|^2=4r^4(\sum_i p_i^2-1/7)\leq 4r^4\cdot8/35.$$

Así $\|b\|\leq\sqrt{8/245}r^2+\sqrt{2/7}r^3/6$. Para $\chi=\alpha\chi_0+y$, $y\in H$, la ecuación de bloques da $y=-\alpha(C-EI)^{-1}b$. Como $|\alpha|\leq1$,

$$\boxed{1-\Psi_P\leq\left[\frac{\sqrt{8/245}r^2+\sqrt{2/7}r^3/6}{7-\sqrt2r-r^2/7}\right]^2.}$$

La cota general del Liber CLIX permite asimismo sustituir el lado derecho $U$ por $U/(1+U)$ sin perder validez. Para decisiones con fracciones exactas usamos la cota más conservadora

$$U(r)=\left[\frac{181r^2/1000+9r^3/100}{7-283r/200-r^2/7}\right]^2,$$

pues $181/1000>\sqrt{8/245}$, $9/100>\sqrt{2/7}/6$ y $283/200>\sqrt2$. Todas las comparaciones de raíces se reducen a comparaciones de cuadrados racionales positivos. El numerador crece y el denominador positivo decrece para $0\leq r\leq1$, luego la cota es uniforme sobre cada bola horizontal.

$$\boxed{\|\varphi\|\leq9/50\quad\Longrightarrow\quad\Psi_P\geq1-U(9/50)>0.999999.}$$

En efecto $U(9/50)\approx8.984574730587378\cdot10^{-7}$, y el límite inferior de fidelidad es aproximadamente $0.9999991015425269$. La comparación estricta con $10^{-6}$ es racional exacta. La cuadrícula de paso $10^{-6}$ admite $r=0.184597$, mientras $0.184598$ no satisface esta cota conservadora; ello no determina el radio máximo verdadero.

### Certificado por energía en la carta local

La ecuación de Schur da $E=a-b^\dagger(C-EI)^{-1}b$ (la componente $\alpha$ no se anula). La desigualdad $1-\cos x\geq x^2/2-x^4/24$ implica $a\geq t^2/7-t^4/84$, donde $t=\|\varphi\|$. Para $0\leq t\leq r\leq1$ se obtiene $E\geq c(r)t^2$, con

$$c(r)=\frac17-\frac{r^2}{84}-\frac{r^2(181/1000+9r/100)^2}{7-283r/200-r^2/7}.$$

Evaluando exactamente $c(1)=93965423/799995000>1/9$ y $c(1/4)=804522577/5676720000>7/50$. Si $t\leq1$ y $E\leq9/2000=0.0045$, primero $t^2\leq9E\leq0.0405<1/16$, luego $t\leq1/4$. La segunda cota da $t^2\leq(50/7)E\leq9/280<81/2500$, así $t<0.18$ y se aplica el certificado anterior. El umbral es local: para fases fuera de esta carta, una energía pequeña no asegura proximidad al origen en la representación elegida.

$$\boxed{\|\varphi\|\leq1,\ E\leq0.0045\ \Longrightarrow\ \Psi_P\geq0.999999.}$$

## Liber CLXIII — Laboratorium Extremalis

Se utiliza la incidencia de $K_7$, una base ortonormal de su núcleo obtenida por SVD y 100 inicializaciones BFGS de la concentración sobre la esfera parametrizada mediante normalización (semilla 1417). Las cien optimizaciones alcanzaron $13/35$ dentro de $10^{-9}$. La Hessiana restringida al espacio tangente de dimensión 14 presenta seis autovalores próximos a $-48/35$, cuatro a $-4/5$ y cuatro a $-16/35$. Estas identificaciones espectrales son numéricas; el máximo global se demuestra sin recurrir a la optimización. Se verifican además 1000 direcciones aleatorias a radio 0.18 sin violaciones de la cota finita.

El siguiente cálculo diagonaliza directamente el laplaciano magnético a lo largo de la dirección extremal normalizada. Las cifras de doble precisión se obtienen calculando el defecto por proyección ortogonal, no por sustracción de dos números cercanos a uno.

| Radio | Energía | Defecto | Defecto / E² |
|---:|---:|---:|---:|
| 0.1800 | 0.00461719084 | 7.03604259e-07 | 0.033004473509 |
| 0.1000 | 0.00142748769 | 6.67581312e-08 | 0.032761171965 |
| 0.0500 | 0.000357075131 | 4.16679419e-09 | 0.032680059705 |
| 0.0250 | 8.92814815e-05 | 2.60337313e-10 | 0.032659809023 |
| 0.0125 | 2.2321164e-05 | 1.62697176e-11 | 0.032654748052 |

El cociente converge a 8/245 desde valores superiores. La ley extremal debe distinguirse de la cota efectiva de fidelidad. Los ensayos de doble precisión aportan contraste, no reemplazan la demostración ni constituyen aritmética intervalar. Las siete pruebas racionales del núcleo K₇ verifican las constantes, la clasificación de casos ejemplares, la escala, las entradas inválidas y la monotonía de la cota.

**Conclusión.** Una circulación puede conservar el balance y la energía mientras cambia la distribución de intensidades. La pseudoinversa del laplaciano revela la manera en que la geometría transforma dicha distribución en deformación del estado. En K₇ el extremo agudo es 8/245; la geometría general conserva la ley mediante el problema de Poisson.

*TUYOYOTU · VII · πCODE · QCAL ∞³ · Soli Deo Gloria.*
