-- Caso demostrativo: cargar clientes_demo.csv en una tabla llamada clientes
-- 1. Resumen por segmento
SELECT segmento, COUNT(*) AS clientes,
       ROUND(100.0 * SUM(CASE WHEN baja_12m = 'Sí' THEN 1 ELSE 0 END) / COUNT(*), 1) AS tasa_baja_pct,
       ROUND(SUM(valor_mensual_eur), 2) AS valor_mensual_total
FROM clientes GROUP BY segmento ORDER BY tasa_baja_pct DESC;

-- 2. Clientes de riesgo alto para una campaña de retención
SELECT cliente_id, segmento, canal_preferido, satisfaccion_1_5, riesgo_estimado_pct
FROM clientes WHERE riesgo_estimado_pct >= 65 AND baja_12m = 'No'
ORDER BY riesgo_estimado_pct DESC;

-- 3. Motivos declarados de baja
SELECT motivo_baja, COUNT(*) AS casos
FROM clientes WHERE baja_12m = 'Sí'
GROUP BY motivo_baja ORDER BY casos DESC;
