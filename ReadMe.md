# **Discusión**

### 1. Describa la mecánica del juego en términos de lógica proposicional.

Para abordar el juego aplicando lógica proposicional, primero lo que se hizo fue representar el secreto por medio de hechos: para cada una de las 4 posiciones y cada uno de los 6 colores se definió una proposición (por ejemplo pos0_azul) que es true cuando el secreto tiene ese color en esa posición, dando 24 símbolos en total. Con esto, una combinación se plantea como un AND de hechos, y un guess coincide con el secret cuando ambos describen lo mismo, lo que ocurre cuando ese AND, evaluado sobre el modelo del secret, da true.

Además de eso, se definió la base de conocimiento inicial en base a las reglas del juego, en donde nosotros sabíamos que en cada una de las cuatro posiciones disponibles se tenía que tener exactamente un color: al menos uno, planteado como un OR entre los seis colores de esa posición, y como máximo uno, planteado como un Not(And(...)) que impide que dos colores sean verdaderos en la misma posición. También, se sabía que los colores podían aparecer más de una vez, por lo que esto no se restringió.

Finalmente, cada posible secret se representó como un modelo (una combinación de trues y falses). El objetivo es, por medio de lógica proposicional, reducir el espacio de búsqueda con cada intento, quedándonos con las posibilidades que nos darían los mismos resultados (cantidad de colores bien posicionados y colores correctos pero mal posicionados), hasta llegar a un único escenario (la respuesta).

### 2. ¿Qué cláusulas se agregan a la base de conocimiento en base al feedback recibido?

Con cada guess realizado se recibe feedback que indica la cantidad de colores bien posicionados y colores correctos pero que están mal posicionados. Ese feedback se calcula contrastando, posición por posición, el color del guess contra el del secret (si coinciden, se sube el contador de colores bien posicionados), y llevando control de los colores que aparecen tanto en el guess como en el secret para los mal posicionados.

Ahora bien, la cláusula que realmente se agrega a la base de conocimiento se arma a partir de ese feedback: se toman todas las combinaciones que producirían el mismo resultado y se plantean como un OR entre ellas, donde cada combinación es a su vez un AND de hechos (pos_i_color). En pocas palabras, lo que se hace es dejar una cláusula que indica que el secreto debe ser una de las posibles combinaciones compatibles. Esta cláusula se acumula a la base de conocimiento por medio de un AND, de modo que con cada intento nos quedamos solo con los modelos que la satisfacen y el espacio de búsqueda se va reduciendo.

### 3. En términos del feedback (piezas y colores correctos), ¿cuál es la diferencia entre los posibles resultados que puede recibir una propuesta?

Lo que varía entre cada propuesta es el feedback que se retorna, que viene como un par de valores: la cantidad de colores bien posicionados (piezas correctas) y la cantidad de colores que salen en la respuesta pero que están mal posicionados.

La diferencia clave entre esos dos está en cuánta información dan. Una pieza correcta fija tanto el color como su posición, así que es más informativa; en cambio, un color mal posicionado solo confirma que ese color está en el secreto, pero no nos dice en qué posición va. Por eso, dependiendo de los colores y sus posiciones de la propuesta, los posibles resultados van desde 0 hasta 4 piezas correctas, con la condición de que las piezas más los colores no pasen de 4. Los extremos serían (4,0), que significa que ya dimos con el secreto, y (0,0), que indica que ningún color de la propuesta aparece en el secreto y por lo tanto descarta muchísimas combinaciones.

En términos de lógica proposicional, cada resultado distinto define un OR distinto de combinaciones compatibles, y al unirlo a la base de conocimiento selecciona qué modelos siguen teniendo sentido en relación al secreto. Por eso cada feedback impacta de forma diferente en el espacio de búsqueda. Entre más piezas correctas, más se reduce el espacio.

### 4. ¿Por qué es peor tener 1 sola pieza correcta contra 3 piezas correctas?

Porque lo que se busca con cada intento es reducir el espacio de búsqueda para alcanzar el secreto más rápido, y la cantidad de piezas correctas determina qué tanto se recorta ese espacio. Cada pieza correcta fija una posición entera (color y posición a la vez, que es la información más fuerte que vimos en la pregunta anterior), así que entre más piezas correctas, más restringido queda el secreto.

Si tras un intento únicamente una pieza es correcta, nos quedan tres posiciones con incertidumbre, lo que combinatoriamente deja una cantidad considerable de posibilidades y, por lo tanto, puede implicar mayor cantidad de intentos necesarios para llegar a la respuesta. En contraste, si damos con 3 piezas correctas, prácticamente solo queda una posición por resolver, así que el espacio de búsqueda se reduce drásticamente, dejando muy pocas combinaciones posibles, que es lo que necesitamos para ganar el juego.

### 5. ¿Existe conocimiento base sobre las reglas del juego que el agente deba conocer antes de empezar a hacer propuestas?

Sí, esto se ve reflejado en el hecho de que el agente debe ser consciente de que cada posición debe tener un color registrado y que un color puede aparecer en más de una posición. Estas reglas forman la base de conocimiento inicial, donde la condición de exactamente un color por posición se plantea con un OR (al menos uno) y un Not(And(...)) (como máximo uno), y la repetición de colores se refleja en que no se agrega ninguna restricción entre posiciones. El agente también debe conocer los parámetros fijos del juego, las 4 posiciones y los 6 colores posibles, ya que necesita ese conjunto de colores y la longitud para generar y evaluar combinaciones, y además debe saber cómo se interpreta el feedback, qué significan las dos cifras y cómo se calculan, porque sin esa regla no podría inferir qué combinaciones siguen siendo compatibles tras cada intento. Todo este conocimiento base sirve para definir el universo de modelos válidos antes de hacer cualquier propuesta, acotando el espacio a las combinaciones legales para que el agente nunca considere modelos imposibles, como una posición con dos colores o sin ninguno.