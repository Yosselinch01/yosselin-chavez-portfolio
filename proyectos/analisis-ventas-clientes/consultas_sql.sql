-- Ventas por canal
SELECT canal, COUNT(*) AS operaciones, ROUND(SUM(importe_eur),2) AS ventas,
       ROUND(AVG(importe_eur),2) AS ticket_medio
FROM ventas GROUP BY canal ORDER BY ventas DESC;

-- Clientes de mayor valor
SELECT cliente_id, COUNT(*) AS compras, ROUND(SUM(importe_eur),2) AS valor_total
FROM ventas GROUP BY cliente_id ORDER BY valor_total DESC LIMIT 15;

-- Evolución mensual
SELECT substr(fecha,1,7) AS mes, COUNT(*) AS operaciones, ROUND(SUM(importe_eur),2) AS ventas
FROM ventas GROUP BY substr(fecha,1,7) ORDER BY mes;
