-- Caso demostrativo: análisis de ventas y rentabilidad
SELECT categoria, COUNT(*) AS pedidos, SUM(unidades) AS unidades,
       ROUND(SUM(ingresos_eur),2) AS ingresos,
       ROUND(SUM(margen_eur),2) AS margen,
       ROUND(100.0*SUM(margen_eur)/SUM(ingresos_eur),1) AS margen_pct
FROM ventas GROUP BY categoria ORDER BY ingresos DESC;

SELECT canal, COUNT(*) AS pedidos, ROUND(SUM(ingresos_eur),2) AS ingresos,
       ROUND(SUM(margen_eur),2) AS margen
FROM ventas GROUP BY canal ORDER BY margen DESC;

SELECT substr(fecha,1,7) AS mes, ROUND(SUM(ingresos_eur),2) AS ingresos
FROM ventas GROUP BY substr(fecha,1,7) ORDER BY mes;
