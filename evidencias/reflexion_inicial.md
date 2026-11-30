# Reflexión inicial

Este laboratorio me ayudó a entender que trabajar con varios agentes no significa aceptar todo lo que generan. El planificador organizó el requisito, el implementador propuso una solución y el revisor analizó el código y las pruebas, pero sus respuestas también tuvieron errores que fue necesario identificar. MCP sirvió para proporcionar un requisito común y de solo lectura, mientras que CI ejecutó las pruebas y generó el artefacto de entrega.

La prueba de robustez dejó una lección importante: aunque CI detectó el fallo provocado, el cambio se integró antes de corregirlo. Después se abrió otro PR para restaurar la validación y comprobar que las pruebas volvieran a pasar. Esto mostró que una alerta automática no reemplaza la atención de quienes revisan y deciden integrar los cambios.

Me quedo con la idea de que la IA puede ahorrar tiempo y aportar perspectivas útiles, pero la responsabilidad sigue siendo humana. Es necesario verificar sus propuestas, revisar los resultados reales y respetar los puntos de control antes de hacer merge.
