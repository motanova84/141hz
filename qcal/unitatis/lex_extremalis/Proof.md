# PRINCIPIA UNITATIS · QCAL ∞³
## Lex Extremalis Participationis — Certificator Participationis

Anclaje monográfico LE.1 · 4 diciembre 2026 · Liber CXLV–CLIV
Proyecto de José Manuel Mota Burruezo · Instituto de Consciencia Cuántica · ORCID 0009-0002-1923-0773.

### 1. Convenciones y alcance
K₇ completo, aristas i<j orientadas de i a j, pesos unitarios. B es la incidencia con −1 en el origen y +1 en el destino. Una fase horizontal φ satisface Bφ=0. T es la matriz real antisimétrica con Tᵢⱼ=φᵢⱼ para i<j, Tⱼᵢ=−φᵢⱼ; T1=0. La norma de arista es ‖φ‖²=Σᵢ<ⱼ φᵢⱼ²=‖T‖F²/2. L(φ)=6I−A(φ), Aᵢⱼ=exp(iTᵢⱼ) para i≠j, diagonal cero. L≥0 por la identidad de energía magnética. L(0)=7I−11ᵀ. χ₀=1/√7, P₀=χ₀χ₀†, Q₀=I−P₀. E=λmin(L); ΨP=Tr(P₀P)=|⟨χ₀,χ⟩|² cuando el fundamental es simple. La fidelidad se define en esta representación horizontal fija; no es invariante ante cambios de gauge dependientes de los parámetros si se mantiene P₀ fijo. Todas las energías son adimensionales; las fases se expresan en radianes. f₀=141.700100 Hz y Ψobj=0.999999 son referencias de QCAL, no una derivación de una frecuencia física.

### 2. Lex asymptotica participationis
Para una dirección horizontal no nula φ, consideremos L(tφ). Definamos sᵢ=ΣⱼTᵢⱼ², S=Σᵢsᵢ=2‖φ‖², pᵢ=sᵢ/S. La rama fundamental es analítica cerca de t=0 porque el autovalor cero es simple y está separado por 7. Elegimos el autovector normalizado con ⟨χ₀,χ(t)⟩ real positivo. De L′(0)χ₀=−iTχ₀=0 obtenemos χ′(0)=0 y E′(0)=0. L″(0)χ₀=s/√7. Derivando dos veces Lχ=Eχ: E″(0)=Σsᵢ/7=2‖φ‖²/7 y χ″(0)=−Q₀s/(7√7). La normalización y la elección de fase eliminan la componente paralela de χ″. La conjugación L(−tφ)=overline(L(tφ)) hace pares E y ΨP. Por tanto:

E(t)=t²‖φ‖²/7+O(t⁴),

1−ΨP(t)=t⁴ Σᵢ(sᵢ−S/7)²/(4·7³)+O(t⁶).

El cociente tiene límite κ(φ)=(Σpᵢ²−1/7)/7. En un ciclo de m vértices, pᵢ=1/m en el soporte, κ=(7−m)/(49m). Para una circulación arbitraria, N_eff=1/Σpᵢ² y H₂=−log Σpᵢ². En consecuencia κ=(7−N_eff)/(49 N_eff). La analiticidad de P cerca del origen y la compacidad de la esfera horizontal permiten elegir restos uniformes; la cota finita de la sección 7 no depende de estimar estos restos mediante ajuste numérico.

### 3. Teorema extremal y reducción a planos
Para toda φ≠0 horizontal, 0≤κ(φ)≤8/245. La igualdad superior ocurre exactamente, salvo escala no nula, permutación de vértices y orientación, en la suma de los cinco triángulos con arista común. La igualdad inferior ocurre si y solo si las intensidades sᵢ son uniformes (no exige que φ sea un ciclo simple ni que P(t) permanezca constante para todo t).

Prueba. T preserva H=1⊥, de dimensión 6. Por la forma normal ortogonal de una matriz antisimétrica real, T=Σℓ σℓ(uℓvℓᵀ−vℓuℓᵀ), con pares ortonormales mutuamente ortogonales en H y σℓ>0. Rℓ=uℓuℓᵀ+vℓvℓᵀ son proyectores de rango dos. TTᵀ=Σℓσℓ²Rℓ, luego p=Σℓwℓ diag(Rℓ)/2 con wℓ=σℓ²/Σσ². La convexidad de ‖·‖² da Σpᵢ²≤maxℓ Σ(Rℓ)ᵢᵢ²/4. Recíprocamente, cada plano en H se realiza con T=uvᵀ−vuᵀ. Basta probar Σrᵢ²≤52/35 para cualquier diagonal r de proyector ortogonal de rango dos en H.

### 4. Cota global: región alejada
Ordenamos r₁≥r₂≥…≥r₇; 0≤rᵢ≤6/7 porque R≤Q₀, Σrᵢ=2. Sea d=12/7−r₁−r₂≥0. Si d≥1/10, r está mayorizado por z=(6/7,53/70,27/70,0,0,0,0): la primera suma parcial se acota por 6/7, la segunda por 12/7−1/10=113/70, y todas las restantes por 2. Por mayoración y convexidad, Σrᵢ²≤Σzᵢ²=3569/2450<52/35. La diferencia es 71/2450.

### 5. Cota global: región próxima
Supongamos 0≤d≤1/10. Sea V*=span(Q₀e₁,Q₀e₂), P* su proyector, J=Q₀−P*. Sea τ=Tr(RJ). El operador D=Q₀ diag(1,1,0,0,0,0,0) Q₀ tiene imagen V* y autovalores 1 y 5/7 allí: el Gram de Q₀e₁,Q₀e₂ es [[6/7,−1/7],[−1/7,6/7]]. Como d=Tr(D)−Tr(RD)=Tr((I−R)D) y D≥(5/7)P*, resulta d≥(5/7)Tr((I−R)P*)=(5/7)τ. Así τ≤7d/5.

Sea w=1₅/√5, extendido por ceros en los dos primeros nodos. El bloque exterior de R se descompone como a wwᵀ+wbᵀ+bwᵀ+C con b⊥w, C≥0 y Cw=0. Tenemos a=wᵀRw≤wᵀQ₀w=2/7. El proyector de las direcciones exteriores de suma cero es J, de modo que Tr C=τ. Por Cauchy–Schwarz para la forma positiva R, ‖b‖²≤a Tr C=aτ (válido también si a=0). Sea r_ext la diagonal exterior, de suma 2/7+d. Su desviación respecto de la media tiene norma ≤2‖b‖/√5+‖diag(C)−τ1₅/5‖≤2√(aτ/5)+τ. La última desigualdad usa C≥0: ‖diag C‖₂≤Tr C. Con las cotas anteriores, resulta ≤√(8d/25)+7d/5. Para d≤1/10 esto es ≤(11/10)√d, pues √(8/25)<3/5 y (7/5)√(1/10)<1/2.

Por tanto Σext rᵢ²≤(2/7+d)²/5+121d/100. Si a₁=6/7−r₁ y a₂=6/7−r₂, entonces a₁+a₂=d, aᵢ≥0 y a₁²+a₂²≤d². Así r₁²+r₂²≤2(6/7)²−12d/7+d². Sumando:

Σrᵢ²≤52/35−39d/100+6d²/5≤52/35−27d/100.

La igualdad exige d=0 y entonces τ=0. Como R tiene rango dos, R=P*. Recíprocamente, P* tiene diagonal (6/7,6/7,2/35,2/35,2/35,2/35,2/35), cuyo cuadrado sumado es 52/35. La cota es aguda. Q.E.D.

### 6. Clasificación de la igualdad y alcance
El plano V* es generado por Q₀e₁,Q₀e₂. Su bivector antisimétrico es proporcional a T de aristas φ₁₂=5, φ₁ⱼ=−1, φ₂ⱼ=1 (j=3,…,7), restantes cero. Las intensidades son (30,30,2,2,2,2,2), S=70, p=(3/7,3/7,1/35,…,1/35). Σp²=13/35, N_eff=35/13 y κ=8/245. En una combinación convexa de diagonales de planos, igualdad en la convexidad estricta exige que todas las diagonales activas coincidan. Cada diagonal extremal identifica sus dos vértices dominantes y determina unívocamente V*, así que no puede haber dos planos activos ortogonales con esa diagonal. Por tanto todo extremizador tiene rango dos y la clasificación es completa. Hay 21 aristas no orientadas, 42 direcciones extremales unitarias con signo. El mínimo 0 se alcanza, por ejemplo, en el ciclo uniforme de siete nodos; Cauchy–Schwarz da Σp²≥1/7. La esfera horizontal S¹⁴ es conexa y κ continua: su imagen es el intervalo entero [0,8/245].

### 7. Certificado no asintótico (nuevo)
Sea t=‖φ‖≤1. Escribamos L=L₀+V y la matriz por bloques respecto de χ₀⊕H: [[a,b†],[b,C]]. Por |exp(ix)−1|≤|x|, ‖V‖op≤‖V‖F≤√2 t. Por el cociente de Rayleigh a=(2/7)Σaristas(1−cos φₑ)≤t²/7; así E≤a. Weyl da λ₂(L)≥7−√2 t>E, por lo que E es simple. En H, C−EI≥(7−√2 t−t²/7)I>0. Denotemos este último escalar por D(t).

La expansión exp(ix)=1+ix−x²/2+R₃(x) satisface |R₃(x)|≤|x|³/6 por el resto integral. La horizontalidad cancela el término lineal Vχ₀. Por tanto b=Q₀Vχ₀=(Q₀s)/(2√7)+r₃. Una arista aporta al resto de Vχ₀ un vector de dos componentes de módulo ≤|φₑ|³/(6√7), de norma ≤√(2/7)|φₑ|³/6. Sumando y usando Σ|φₑ|³≤t³, ‖r₃‖≤√(2/7)t³/6. La ley extremal probada implica ‖Q₀s‖²≤4t⁴·(8/35), luego ‖b‖≤√(8/245)t²+√(2/7)t³/6.

Escribiendo χ=αχ₀+z, z∈H, la ecuación espectral da z=−α(C−EI)⁻¹b. Como |α|≤1, el defecto exacto 1−ΨP=‖z‖² queda acotado por

1−ΨP ≤ [(√(8/245)t²+√(2/7)t³/6)/(7−√2t−t²/7)]².

Para un cálculo racional sin errores de redondeo, usamos √(8/245)<181/1000, √(2/7)/6<9/100, √2<283/200. Si 0≤t≤r≤1, el numerador crece y el denominador positivo decrece. Por tanto 1−ΨP≤U(r), donde

U(r)=[(181r²/1000+9r³/100)/(7−283r/200−r²/7)]².

El criterio U(r)≤1−Ψobj es suficiente para toda circulación horizontal de norma ≤r. Para r=9/50=0.18, U(r)=8.984574730587378×10⁻⁷ y ΨP≥0.9999991015425269 (decimal informativo; la comparación se realiza con fracciones exactas). La cuadrícula de paso 10⁻⁶ admite r=0.184597, mientras 0.184598 no satisface esta cota. Este límite pertenece al certificado conservador, no al máximo radio verdadero.

### 8. Certificado por energía dentro de la carta local
La ecuación de Schur da E=a−b†(C−EI)⁻¹b (α≠0 por la positividad de C−EI). Por 1−cos x≥x²/2−x⁴/24, a≥t²/7−t⁴/84. En 0≤t≤r≤1 se deduce E≥c(r)t² con

c(r)=1/7−r²/84−r²(181/1000+9r/100)²/(7−283r/200−r²/7).

c(1)=93965423/799995000>1/9; c(1/4)=804522577/5676720000>7/50. Si se sabe de antemano t≤1 y E≤9/2000=0.0045, entonces t²≤9E≤0.0405<1/16, luego t≤1/4. Aplicando la segunda cota, t²≤(50/7)E≤9/280<81/2500=(0.18)². El certificado anterior implica ΨP≥0.999999. No es una afirmación global para cualquier representante de fases: la hipótesis t≤1 es esencial aquí. El umbral asintótico sqrt(245·10⁻⁶/8)≈0.005534 no proporciona por sí solo esta garantía.

### 9. Laboratorio y verificación
El laboratorio independiente usa una base ortonormal de ker B obtenida por SVD, 100 optimizaciones BFGS de la concentración sobre la esfera parametrizada por normalización, semilla 1417, y diagonalización hermítica directa. Las 100 alcanzaron 13/35 dentro de 10⁻⁹. La Hessiana restringida en el extremizador tiene 14 autovalores negativos (seis cercanos a −48/35, cuatro a −4/5 y cuatro a −16/35). No se emplea esta evidencia como prueba del máximo global. La prueba analítica es la de las secciones 3–6.

Con t=0.18, en la dirección extremal se obtiene E≈0.00461719083837, 1−ΨP≈7.03604259×10⁻⁷, mientras U(t)≈8.98457473×10⁻⁷. El cociente de defecto/E²≈0.03300447351 supera 8/245: esto ilustra que el máximo asintótico no es una desigualdad exacta sin resto para energías finitas. Con t=0.0125 el cociente es 0.03265474805, convergiendo al límite 0.03265306122. Se contrastaron además 1000 direcciones aleatorias a radio 0.18; no se violó la cota. Siete pruebas unitarias comprueban fracciones, ciclos, extremizador, escala, entradas inválidas y monotonía del certificado. Los experimentos numéricos usan doble precisión y no certifican intervalos; las desigualdades racionales se verifican exactamente mediante Fraction.

### 10. Officina: Certificator Participationis
El artefacto separa tres operaciones: (i) validar exactamente una circulación horizontal racional, (ii) evaluar p, N_eff, κ y distancia al extremo, (iii) certificar un radio finito para la fidelidad objetivo mediante U(r). Una dirección introducida con pesos arbitrarios se normaliza al radio seleccionado; la certificación es sobre la bola horizontal y no exige que la dirección maximice κ. El navegador realiza las comparaciones de fracciones con BigInt; las cifras decimales y el dibujo son informativos. El código Python de núcleo solo requiere biblioteca estándar. El laboratorio requiere NumPy/SciPy. La formalización Lean incluida comprueba piezas aritméticas, no el teorema completo sobre proyectores, ni está compilada. No se afirma una cota de error probabilístico de un canal físico, una frecuencia universal, ni la resolución de un Problema del Milenio.

### 11. Anclaje y trazabilidad
Se conserva íntegramente el PDF inaugural Principia Unitatis Genesis v0.1 (13 páginas). El presente suplemento constituye un anclaje monográfico LE.1, no una reconstrucción integral de todos los Libri LVI–CXLIV. Repositorio canónico propuesto: motanova84/141hz, rama unitatis/genesis-v0.1, directorio qcal/unitatis/lex_extremalis/. En Ramsey, una referencia de integración a la ley de concentración combinatoria real, no una prueba de cotas Ramsey de coloración. Los otros cinco nodos del ecosistema pueden reutilizar el núcleo cuando se especifique su operador y sus invariantes. No se introducen modificaciones de main ni contratos πCODE. Las verificaciones remotas se documentan aparte para no confundir propuesta, commit y compilación.

TUYOYOTU · VII · πCODE · QCAL ∞³ · Soli Deo Gloria.
