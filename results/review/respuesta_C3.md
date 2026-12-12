He revisado los 13 hallazgos contra `salidas/titulo26_vigente_119-154.txt`, incluidas sus disposiciones relacionadas, y he consultado el historial legislativo de `raw/usc26.xml`. Las 26 citas reproducidas en los candidatos coinciden con el texto vigente.

**Resultado: 1 PUBLICABLE, 2 PUBLICABLES CON MATICES, 3 DUDOSOS y 7 DESCARTADOS.**

He contrastado también las interpretaciones con fuentes externas del IRS y otras publicaciones. No he podido consultar íntegramente el [JCS-1-26 de la JCT](https://www.jct.gov/publications/2026/jcs-1-26/) ni sus erratas. Por tanto, las indicaciones de novedad no constituyen una certificación de originalidad. Tampoco considero acreditadas las estimaciones agregadas de afectados o recaudación que los candidatos califican como conjeturas.

### C-B1-01

- veredicto: DUDOSO
- motivo: La aritmética es correcta. El § 164(b)(7)(B)(i) reduce el límite íntegro en un 30 % del exceso sobre el umbral individual y el § 164(b)(6)(B) divide después el resultado por dos, produciendo una reducción efectiva del 15 %. Las [instrucciones oficiales del Schedule A, líneas 7 a 10](https://www.irs.gov/instructions/i1040sca), confirman exactamente ese orden. La simetría de los restantes parámetros constituye un indicio de descuido, pero ninguna disposición exige que dos declaraciones separadas produzcan conjuntamente el mismo resultado que una conjunta. Además, el ejemplo omite la deducción estándar del § 63(c) y las restricciones del § 63(c)(6)(A).
- efecto_real: En el ejemplo de 2025, los límites son efectivamente 25.000 dólares entre ambos cónyuges frente a 10.000 conjuntamente. Sin otras deducciones detalladas, el ahorro es cero, porque la deducción estándar conjunta asciende a 31.500 dólares y las dos individuales suman lo mismo. Con suficientes deducciones adicionales, el ahorro potencial de 5.250 dólares al 35 % es plausible. [IRS, Publication 501](https://www.irs.gov/publications/p501).
- novedad: El IRS ya publica el mecanismo de cálculo. No me consta que esté publicado como error legislativo.
- corrección_propuesta: Si el Congreso pretende mantener la proporcionalidad para cónyuges con ingresos iguales, sustituir el 30 % por el 60 % para declaraciones separadas en el § 164(b)(7)(B)(i).

### C-B1-02

- veredicto: PUBLICABLE
- motivo: El § 163(h)(3)(F)(ii)(I) conserva literalmente la remisión a `(i)(III)`, que ahora regula primas de seguros hipotecarios y carece de una prueba basada en la fecha de contratación de la deuda. La regla que necesita esa fecha se encuentra en `(i)(IV)`. El historial del XML confirma que la Public Law 119-21, § 70108(a)(1)(B)–(D), renumeró las disposiciones y corrigió expresamente la remisión equivalente de `(i)(V)`, dejando intacta la de refinanciaciones. El § 163(h)(3)(B)(i) conserva la condición de deuda de adquisición, pero no conserva por sí solo su fecha original. La limitación temporal de `(ii)(II)` refuerza la conclusión de que la remisión superviviente es accidental. [Texto codificado del § 163](https://uscode.house.gov/us/usc/119-124/t26/s163/).
- efecto_real: Propietarios que mantienen deuda de adquisición anterior al 16 de diciembre de 2017, refinanciada sin exceder el principal protegido y dentro del plazo aplicable. En el ejemplo, la lectura literal expone a perder aproximadamente 13.000 dólares anuales de intereses deducibles sobre un saldo constante, equivalentes a 4.550 dólares de impuesto al 35 %. No consta que el IRS haya aplicado efectivamente esa pérdida ni cuántos hogares resultarían afectados.
- novedad: No me consta que esté publicado como defecto. Los editores del *US Code* documentan la renumeración, pero no he encontrado en el XML una advertencia específica sobre esta remisión.
- corrección_propuesta: En el § 163(h)(3)(F)(ii)(I), sustituir `clause (i)(III)` por `clause (i)(IV)`.

### C-B1-03

- veredicto: PUBLICABLE CON MATICES
- motivo: El § 23(a)(4) convierte parte del crédito por adopción en crédito reembolsable de la subparte C, lo que activa el § 6401(b)(1), pero el § 6211(b)(4)(A) omite el § 23 de su enumeración de créditos computables como impuesto negativo. Existe un antecedente especialmente convincente en el XML: cuando el crédito por adopción fue temporalmente reembolsable en 2010–2011 bajo el antiguo § 36C, el Congreso sí añadió expresamente ese precepto al § 6211(b)(4)(A). El § 6201(a)(3) únicamente ofrece una vía especial para determinadas retenciones y pagos estimados excesivos. El propio IRS explicó las consecuencias procesales de una omisión análoga relativa al crédito por hijos en el [memorando 200235031](https://www.irs.gov/pub/irs-sca/0235031.pdf), aunque ese documento no es vinculante. La afirmación de que el Gobierno necesariamente debe demandar en todos los casos resulta demasiado categórica.
- efecto_real: Familias cuyo crédito reembolsable ya se haya abonado indebidamente y cuya regularización no genere otra deuda tributaria. Están potencialmente en juego hasta 5.000 dólares por menor en 2025 y 5.120 en 2026. La recuperación judicial del § 7405 está sujeta al plazo general de dos años del § 6532(b), ampliable a cinco en determinados supuestos. [IRS, instrucciones del Form 8839](https://www.irs.gov/instructions/i8839).
- novedad: No me consta que esté publicada esta omisión de 2025. El [historial del § 6211](https://www.law.cornell.edu/uscode/text/26/6211) documenta el precedente legislativo de 2010.
- corrección_propuesta: Insertar `23 by reason of subsection (a)(4) thereof,` antes de la referencia al § 24 en el § 6211(b)(4)(A).

### C-B1-04

- veredicto: DESCARTAR
- motivo: La exclusión de determinadas propinas de autónomos es real, pero el § 224(a) impone expresamente el requisito documental, mientras que los apartados (c) y (d)(3) establecen condiciones adicionales de elegibilidad. El umbral de 2.000 dólares de los §§ 6041 y 6041A comienza en 2026, y la doble condición de 20.000 dólares y 200 operaciones del § 6050W(e) se aplica específicamente a determinados intermediarios de pago. La disposición transitoria de la Public Law 119-21, § 70201(k), y el [Notice 2025-69](https://www.irs.gov/irb/2025-50_IRB) flexibilizan el desglose de las propinas en 2025. El Tesoro y el IRS examinaron expresamente este problema en la reglamentación definitiva de 2026 y justificaron el requisito como medida contra la reclasificación abusiva de ingresos.
- efecto_real: Los autónomos sin declaración informativa admisible pueden perder la deducción de 3.000 o 6.000 dólares de los ejemplos, siempre que se cumplan las restantes condiciones. El efecto económico es real y responde a una restricción documental deliberada.
- novedad: Recogido expresamente en el [Internal Revenue Bulletin 2026-18, reglamentación definitiva del § 224](https://www.irs.gov/irb/2026-18_IRB), incluidos los pagos en efectivo y los importes inferiores a los umbrales.
- corrección_propuesta: Admitir pruebas alternativas exigiría una ampliación legislativa del beneficio fiscal.

### C-B1-05

- veredicto: DESCARTAR
- motivo: Los §§ 3121(a)(18), 3306(b)(13) y 3401(a)(18) omiten efectivamente el § 128, pero la exclusión de la renta bruta no implica automáticamente una exclusión de todas las bases salariales. El Tesoro y el IRS abordaron expresamente la cuestión en el [Internal Revenue Bulletin 2026-37](https://www.irs.gov/irb/2026-37_irb), confirmando la sujeción general a FICA y FUTA y anunciando que las aportaciones excluibles no estarán sujetas a retención federal sobre la renta. Además, el § 6051(c) permite exigir información adicional y el IRS ya ha establecido el código TA de la casilla 12 del W-2. La analogía del § 128(c) con ciertos requisitos del § 129(d) tampoco incorpora automáticamente su régimen de cotización.
- efecto_real: Una aportación de 2.500 dólares puede generar aproximadamente 191,25 dólares de FICA para el empleado y otros tantos para el empleador, si no se supera la base máxima correspondiente. No queda acreditada la retención indebida ni la imposibilidad de declarar correctamente la aportación.
- novedad: Cuestión expresamente tratada por el IRS en el boletín citado y en las [instrucciones del W-2 de 2026](https://www.irs.gov/instructions/iw2w3).
- corrección_propuesta: Excluir también estas aportaciones de FICA y FUTA sería una modificación sustantiva de política tributaria.

### C-B1-06

- veredicto: DESCARTAR
- motivo: El candidato omite la disposición decisiva del § 530A(a), que permite establecer excepciones al régimen general de las IRA mediante la propia sección, reglamentos o directrices del Tesoro. Los §§ 530A(b)(1)(C)(i)(II), (c)(2)(B) y (h)(5) establecen un sistema especial de límites y aportaciones excesivas, mientras que el § 530A(e) contempla expresamente la transferencia íntegra entre fiduciarios. El [Notice 2025-68](https://www.irs.gov/irb/2025-52_IRB) confirma que las aportaciones generales cualificadas, las transferencias cualificadas y los pagos piloto carecen de límite anual. La [propuesta reglamentaria de marzo de 2026](https://www.irs.gov/irb/2026-13_IRB) abordó incluso de forma expresa la coordinación entre los §§ 408(a)(1) y 530A(c)(2).
- efecto_real: No consta. El traslado íntegro de los 12.000 dólares del ejemplo está contemplado por el régimen especial.
- novedad: Cuestión resuelta en las directrices del IRS citadas y desarrollada posteriormente en el [Internal Revenue Bulletin 2026-44](https://www.irs.gov/irb/2026-44_irb).
- corrección_propuesta: No procede.

### C-B1-07

- veredicto: DUDOSO
- motivo: Es cierto que el § 172(d) excluye expresamente las deducciones de los §§ 151 y 199A, pero guarda silencio sobre los §§ 224 y 225. La [regulación § 1.172-3(a)(3)](https://www.law.cornell.edu/cfr/text/26/1.172-3) considera los salarios ingresos empresariales para estos fines, lo que da cierta base al argumento. Sin embargo, la naturaleza de los ingresos no determina automáticamente la atribución de la deducción, y el § 224(c) excluye expresamente de su regla a los empleados, categoría a la que pertenece el camarero del ejemplo. Tampoco las fechas de terminación de los §§ 224(h) y 225(g) demuestran que el Congreso quisiera impedir cualquier efecto posterior de una pérdida válidamente generada. Si los 40.000 dólares fueran propiamente gastos de puesta en marcha, habría que aplicar además las limitaciones del § 195.
- efecto_real: Una pérdida fiscal adicional de 20.000 dólares es matemáticamente posible bajo la interpretación propuesta y suponiendo que los gastos empresariales sean íntegramente deducibles. Su utilización posterior estaría generalmente limitada por el § 172(a)(2). No consta que el IRS admita ese cálculo.
- novedad: No me consta que esté publicado. Las [instrucciones del Form 172](https://www.irs.gov/instructions/i172) consultadas son anteriores a la reforma y no resuelven específicamente esta cuestión.
- corrección_propuesta: Si se pretende impedir que estas deducciones generen pérdidas trasladables, añadir una exclusión expresa de los §§ 224 y 225 al § 172(d).

### C-B1-08

- veredicto: DUDOSO
- motivo: El tenor del § 1402(a) proporciona una base razonable para discutir si la deducción del § 224 es atribuible a la actividad empresarial del autónomo. Los apartados 1402(a)(4), (7) y (16) excluyen determinadas deducciones, pero ninguno menciona el § 224. Sin embargo, el § 224(c) establece un límite calculado por actividad sin ordenar expresamente que la deducción reduzca los rendimientos sujetos a cotización. El IRS mantiene que las propinas de los autónomos están sujetas al impuesto sobre el trabajo por cuenta propia y el Schedule SE parte del beneficio empresarial previo a la deducción del Schedule 1-A. La posible tensión interpretativa merece estudio, aunque no demuestra una omisión legislativa involuntaria.
- efecto_real: La diferencia hipotética de 1.413 dólares sobre 10.000 de propinas es aritméticamente correcta conforme a los §§ 1401 y 1402(a)(12). No consta que pueda obtenerse legalmente ese ahorro mediante la interpretación propuesta.
- novedad: No me consta que esté publicado el argumento específico sobre la omisión en el § 1402(a). El tratamiento administrativo figura en las [directrices del IRS sobre propinas](https://www.irs.gov/businesses/small-businesses-self-employed/tip-recordkeeping-and-reporting) y en el [Schedule SE de 2026](https://www.irs.gov/pub/irs-pdf/f1040sse.pdf).
- corrección_propuesta: Aclarar expresamente en el § 1402(a) que la deducción del § 224 no reduce los rendimientos netos del trabajo por cuenta propia, si se quiere consolidar el criterio administrativo.

### C-B1-09

- veredicto: DESCARTAR
- motivo: La expresión `allowable` del § 199A(c)(4)(D) admite razonablemente la lectura de la cantidad legalmente deducible después de aplicar los límites del § 224. De hecho, el § 224(b)(2)(A) especifica expresamente que su cálculo se realiza después de aplicar el límite del apartado (b)(1), lo que debilita la interpretación del candidato. Las [instrucciones del Form 8995-A de 2025](https://www.irs.gov/pub/irs-pdf/i8995a.pdf) ordenan excluir del QBI los importes deducidos por propinas. Además, el ejemplo omite el límite independiente del 20 % de la renta imponible previsto en el § 199A(a)(2).
- efecto_real: Para un soltero en 2025 con 90.000 dólares de renta bruta ajustada, sin plusvalías netas ni otras circunstancias especiales, la deducción estándar de 15.750 dólares y los 25.000 de propinas dejan una base de 49.250 dólares. El límite de la deducción del § 199A sería 9.850 dólares bajo ambas interpretaciones del ejemplo. La pérdida de 3.000 dólares alegada no se demuestra.
- novedad: El IRS ya ha publicado su criterio de cálculo. No me consta que esté publicada la interpretación alternativa como defecto legislativo.
- corrección_propuesta: No procede, aunque podría precisarse que la exclusión alcanza únicamente el importe deducible después de aplicar los límites del § 224.

### C-B1-10

- veredicto: PUBLICABLE CON MATICES
- motivo: La Public Law 119-21, § 70111(a), sustituyó íntegramente el § 68 para ejercicios iniciados después del 31 de diciembre de 2025, y su nuevo apartado (b) contiene exclusivamente una regla de coordinación. Los §§ 1(f)(7)(A), 151(d)(3)(A) y (B), 164(b)(5)(H)(ii)(III) y 642(b)(2)(C)(i)(I) conservan remisiones incompatibles con la nueva redacción. El problema operativo más claro afecta al límite de renta hasta el cual deben elaborarse las tablas opcionales de impuestos sobre ventas. El supuesto perjuicio a los fideicomisos de discapacidad está exagerado, pues el § 642(b)(2)(C)(iii) establece una cantidad sustitutiva cuando la exención personal es cero y el IRS publica una exención de 5.300 dólares para 2026. [Manual del IRS sobre fideicomisos](https://www.irs.gov/irm/part3/irm_03-011-014r).
- efecto_real: Indeterminación textual del alcance mínimo de las tablas que debe elaborar el Tesoro. Las restantes remisiones tienen efectos principalmente residuales o formales. No consta una pérdida tributaria cuantificable para contribuyentes concretos.
- novedad: **Ya señalado por los editores del *US Code*.** Las notas `References in Text` de los cuatro artículos en `raw/usc26.xml` identifican la desaparición de las disposiciones remitidas. Véase también la [nota editorial oficial del § 164](https://uscode.house.gov/us/usc/119-154/t26/s164/).
- corrección_propuesta: Eliminar las remisiones residuales de los §§ 1 y 151, establecer expresamente el alcance de las tablas del § 164 y adaptar la referencia del § 642 al régimen vigente de los fideicomisos.

### C-B1-11

- veredicto: DESCARTAR
- motivo: Las remisiones al § 24(i)(1) han quedado textualmente desactualizadas, pero la Public Law 119-21, § 70104(f), dispone expresamente que la modificación se aplica a ejercicios iniciados después del 31 de diciembre de 2024. Las controversias correspondientes a 2021 siguen sometidas a la legislación aplicable a ese ejercicio, incluido el antiguo § 24(i)(1). Los §§ 24(k)(2)(B) y 24(k)(3)(C)(ii)(II) contienen reglas específicas posteriores a 2021, mientras que el § 7527A(f) limita los anticipos al segundo semestre de aquel año. Además, el § 7806(a) priva de efecto jurídico propio a la remisión introducida mediante `see` en el § 24(k)(2)(A)(i). No queda demostrado que las referencias residuales alteren actualmente la fórmula de Samoa Americana ni las liquidaciones de 2021.
- efecto_real: No consta.
- novedad: El historial editorial del § 24 documenta la sustitución del antiguo apartado (i) y su fecha de aplicación. No me consta que esté publicado el supuesto perjuicio procesal.
- corrección_propuesta: Como limpieza técnica, identificar expresamente la versión de 2021 en las remisiones históricas que continúen siendo necesarias.

### C-B1-12

- veredicto: DESCARTAR
- motivo: El § 151(d)(5)(B) ordena ignorar la reducción a cero para determinar, a efectos de cualquier otra disposición del título, si existe derecho a la deducción del § 151, cuyo apartado (c) incorpora precisamente la definición de dependiente del § 152. La cuestión interpretativa fue examinada expresamente por el Tesoro en 2018 y en la reglamentación definitiva de 2020. Aunque el § 1.152-2(e) del reglamento conserva referencias temporales hasta 2025, el IRS ha publicado después de la reforma un umbral de 5.300 dólares para 2026. Además, el § 21(b)(1)(B) excluye expresamente la prueba del § 152(d)(1)(B) para determinados dependientes incapaces de cuidarse por sí mismos. No resulta sostenible presentar como consecuencia vigente la desaparición de los familiares dependientes.
- efecto_real: No consta pérdida de beneficios por aplicación de un umbral de cero. El límite reconocido por el IRS es de 5.200 dólares en 2025 y de 5.300 en 2026.
- novedad: Cuestión ya tratada en el [Notice 2018-70](https://www.irs.gov/pub/irs-drop/n-18-70.pdf), la [reglamentación definitiva de 2020](https://www.irs.gov/irb/2020-45_IRB) y el [Revenue Procedure 2025-32, apartado 4.23](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf).
- corrección_propuesta: Actualizar el alcance temporal del reglamento y, por claridad, incorporar al § 152(d)(1)(B) una regla expresa de cálculo sin la reducción del § 151(d)(5)(A).

### C-B1-13

- veredicto: DESCARTAR
- motivo: El § 25A(g)(1)(A) carece efectivamente de la fórmula explícita sobre declaraciones conjuntas del § 24(h)(7)(A)(i), mientras que su apartado (C) incorpora únicamente la definición de número de la Seguridad Social. Sin embargo, el § 25A(g)(1)(A)(ii) excluye expresamente al cónyuge del requisito adicional aplicable al estudiante y el § 25A(g)(6) exige declaración conjunta a los casados. El IRS ha resuelto específicamente el supuesto planteado, admitiendo que solo uno de los cónyuges disponga de un SSN válido incluso cuando el estudiante sea el otro cónyuge. El § 6213(g)(2)(J) se limita a los identificadores efectivamente exigidos por el § 25A(g)(1). La diferente exigencia para un estudiante dependiente está respaldada por el propio texto.
- efecto_real: Los matrimonios del ejemplo pueden acceder, si reúnen los restantes requisitos, al crédito American Opportunity de hasta 2.500 dólares, de los que hasta 1.000 pueden ser reembolsables conforme al § 25A(i). No se acredita una pérdida indebida ni una concesión contraria a la intención legislativa.
- novedad: Supuesto expresamente resuelto en el [manual del IRS, apartado 21.6.3](https://www.irs.gov/irm/part21/irm_21-006-003r), y en el [borrador de instrucciones del Form 8863 de 2026](https://www.irs.gov/pub/irs-dft/i8863--dft.pdf).
- corrección_propuesta: Podría explicitarse el requisito de un SSN válido por matrimonio en el § 25A(g)(1)(A)(i), manteniendo la excepción actual para el cónyuge estudiante.

## Hallazgos publicables, por orden de interés para una nota de prensa

1. **C-B1-02 — La remisión equivocada que amenaza la deducción hipotecaria de quienes refinancian.** PUBLICABLE. Es el hallazgo más sólido del lote. La renumeración, la corrección selectiva de otra remisión y la función de la disposición afectada acreditan el defecto. El perjuicio económico debe presentarse como riesgo derivado de la lectura literal, pendiente de comprobar su aplicación administrativa.

2. **C-B1-03 — El Congreso hizo reembolsable el crédito por adopción y omitió adaptar el procedimiento de recuperación.** PUBLICABLE CON MATICES. El precedente legislativo de 2010 proporciona evidencia particularmente valiosa de una omisión involuntaria. Debe evitarse afirmar que los reembolsos indebidos son irrecuperables o que necesariamente habrá que demandar a todas las familias afectadas.

3. **C-B1-10 — Cuatro artículos del Código Tributario siguen remitiendo a reglas que han desaparecido.** PUBLICABLE CON MATICES. El defecto textual es incontrovertible, pero su repercusión económica es limitada y los editores oficiales ya lo han identificado. Tiene interés como ejemplo documentado de deficiente coordinación legislativa, sin presentarlo como descubrimiento original.