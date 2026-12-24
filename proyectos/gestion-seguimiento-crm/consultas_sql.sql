-- Bandeja de casos CRM
SELECT estado, COUNT(*) AS casos FROM casos GROUP BY estado ORDER BY casos DESC;
SELECT tipo, COUNT(*) AS volumen FROM casos GROUP BY tipo ORDER BY volumen DESC;
SELECT * FROM casos WHERE prioridad='Alta' AND estado <> 'Resuelto' ORDER BY dias_abierto DESC;
