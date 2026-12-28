CREATE TABLE dim_fecha AS
WITH RECURSIVE dias(fecha) AS (
    SELECT '2025-01-01'
    UNION ALL
    SELECT date(fecha, '+1 day') FROM dias WHERE fecha < '2026-11-30'
)
SELECT fecha,
       CAST(strftime('%Y', fecha) AS INTEGER) AS anio,
       CAST(strftime('%m', fecha) AS INTEGER) AS mes
FROM dias;

CREATE TABLE dim_provincia AS
SELECT ROW_NUMBER() OVER (ORDER BY provincia) AS id_provincia, provincia
FROM (SELECT DISTINCT provincia FROM staging);

CREATE TABLE dim_marca AS
SELECT ROW_NUMBER() OVER (ORDER BY marca) AS id_marca, marca, es_china
FROM (SELECT DISTINCT marca, es_china FROM staging);

CREATE TABLE dim_tipo AS
SELECT ROW_NUMBER() OVER (ORDER BY tipo) AS id_tipo, tipo
FROM (SELECT DISTINCT tipo FROM staging);

CREATE TABLE dim_origen AS
SELECT ROW_NUMBER() OVER (ORDER BY origen) AS id_origen, origen
FROM (SELECT DISTINCT origen FROM staging);

CREATE TABLE fact_inscripciones AS
SELECT s.fecha, p.id_provincia, m.id_marca, t.id_tipo, o.id_origen,
       COUNT(*) AS unidades
FROM staging s
JOIN dim_provincia p ON p.provincia = s.provincia
JOIN dim_marca m ON m.marca = s.marca
JOIN dim_tipo t ON t.tipo = s.tipo
JOIN dim_origen o ON o.origen = s.origen
GROUP BY s.fecha, p.id_provincia, m.id_marca, t.id_tipo, o.id_origen;