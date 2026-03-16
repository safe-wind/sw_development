-- 1.2: Durata media dei noleggi in minuti
SELECT
    AVG(durata_minuti) AS durata_media_minuti
FROM dw.fact_noleggi;
-- 1.3: Distanza media percorsa per noleggio in km
SELECT
    AVG(distanza_km) AS distanza_media_km
FROM dw.fact_noleggi;

-- 3.1: Le 10 città con più noleggi
SELECT
    s.nome_stazione, 
    n.stazione_partenza_key,
    count(*) partenze,


-- 3.2: Le 10 stazioni di partenza più popolari in una città specifica (es. Berlino)
