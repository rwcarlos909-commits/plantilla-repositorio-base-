# Decision de personalizacion

## 1. El problema
El asistente miniappedtech_rural requiere responder consultas sobre oportunidades de formación #y empleo local acotadas a la geolocalización del usuario en Chile. La información de convocatorias #y programas comunales cambia constantemente y requiere actualización oportuna a costo de infraestructura $0 USD.

## 2. Resultado del metodo de decision
- RAG: 5 puntos
- PEFT: 1 puntos
- Fine-tuning completo: 0 puntos

## 3. Tecnica elegida y por que
Se elige **['RAG']** como la técnica principal. Dado que la información territorial y de capacitaciones en Chile cambia periódicamente por comuna, RAG nos permite actualizar el conocimiento en ChromaDB en minutos sin incurrir en costos de reentrenamiento ni etiquetado humano.

## 4. Que necesitarias para ejecutarla
Para ejecutar la solución RAG se requiere indexar el corpus de datos públicos territoriales en ChromaDB (documentos de convocatorias SENCE y ofertas de empleo local por comuna) y actualizar la base de datos vectorial al menos 1 vez al mes.