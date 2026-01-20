--
-- PostgreSQL database dump
--

\restrict bwbxFAG0LGsk0dzkB4uBYB0zUrHjQIHyUR9A7yuiyqmZeF2PZagKN3aldFSSb8t

-- Dumped from database version 18.1
-- Dumped by pg_dump version 18.1

-- Started on 2026-01-19 19:14:30

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- TOC entry 6 (class 2615 OID 16389)
-- Name: test; Type: SCHEMA; Schema: -; Owner: postgres
--

CREATE SCHEMA test;


ALTER SCHEMA test OWNER TO postgres;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 223 (class 1259 OID 16425)
-- Name: Answers; Type: TABLE; Schema: test; Owner: postgres
--

CREATE TABLE test."Answers" (
    "Id" bigint NOT NULL,
    "Attempt_id" bigint NOT NULL,
    "Question_id" bigint NOT NULL,
    "Score" bigint,
    "Feedback" text
);


ALTER TABLE test."Answers" OWNER TO postgres;

--
-- TOC entry 225 (class 1259 OID 16444)
-- Name: Answers_Id_seq; Type: SEQUENCE; Schema: test; Owner: postgres
--

ALTER TABLE test."Answers" ALTER COLUMN "Id" ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME test."Answers_Id_seq"
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 222 (class 1259 OID 16405)
-- Name: Attempts; Type: TABLE; Schema: test; Owner: postgres
--

CREATE TABLE test."Attempts" (
    "Id" bigint NOT NULL,
    "User_id" bigint CONSTRAINT "Attempts_User_Id_not_null" NOT NULL
);


ALTER TABLE test."Attempts" OWNER TO postgres;

--
-- TOC entry 226 (class 1259 OID 16445)
-- Name: Attempts_Id_seq; Type: SEQUENCE; Schema: test; Owner: postgres
--

ALTER TABLE test."Attempts" ALTER COLUMN "Id" ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME test."Attempts_Id_seq"
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 221 (class 1259 OID 16397)
-- Name: Questions; Type: TABLE; Schema: test; Owner: postgres
--

CREATE TABLE test."Questions" (
    "Id" bigint NOT NULL,
    "Enunciado" text NOT NULL,
    "RespuestaIdeal" text NOT NULL
);


ALTER TABLE test."Questions" OWNER TO postgres;

--
-- TOC entry 224 (class 1259 OID 16443)
-- Name: Questions_Id_seq; Type: SEQUENCE; Schema: test; Owner: postgres
--

ALTER TABLE test."Questions" ALTER COLUMN "Id" ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME test."Questions_Id_seq"
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 220 (class 1259 OID 16390)
-- Name: Users; Type: TABLE; Schema: test; Owner: postgres
--

CREATE TABLE test."Users" (
    "Id" bigint NOT NULL,
    "Nombre" text NOT NULL
);


ALTER TABLE test."Users" OWNER TO postgres;

--
-- TOC entry 227 (class 1259 OID 16446)
-- Name: Users_Id_seq; Type: SEQUENCE; Schema: test; Owner: postgres
--

ALTER TABLE test."Users" ALTER COLUMN "Id" ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME test."Users_Id_seq"
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 4932 (class 0 OID 16425)
-- Dependencies: 223
-- Data for Name: Answers; Type: TABLE DATA; Schema: test; Owner: postgres
--

COPY test."Answers" ("Id", "Attempt_id", "Question_id", "Score", "Feedback") FROM stdin;
\.


--
-- TOC entry 4931 (class 0 OID 16405)
-- Dependencies: 222
-- Data for Name: Attempts; Type: TABLE DATA; Schema: test; Owner: postgres
--

COPY test."Attempts" ("Id", "User_id") FROM stdin;
1	1
2	1
3	1
4	1
5	1
6	1
7	1
8	1
9	1
10	1
11	1
12	1
13	1
14	1
15	1
16	1
\.


--
-- TOC entry 4930 (class 0 OID 16397)
-- Dependencies: 221
-- Data for Name: Questions; Type: TABLE DATA; Schema: test; Owner: postgres
--

COPY test."Questions" ("Id", "Enunciado", "RespuestaIdeal") FROM stdin;
1	Describe las características que debe tener un speech para rebatir objeciones y fidelizar nuestros conductores.	Empatía genuina, Escucha activa y validación, Lenguaje sencillo y directo, Enfoque en beneficio no en norma, Transparencia y honestidad, Seguridad y convicción, Tono positivo y orientado a solución, Personalización
2	¿Qué es Verify? ¿Para qué lo usamos?	Verify es la herramienta principal usada en el mercado de Perú, con el fin de agregar, añadir o realizar cambios de vehículos. Así mismo, conocer el estado del perfil de un Driver (Conductor) definir si es apto para conducir con Cabify.
3	¿Cuáles son los datos que se requieren para reevaluar un conductor en el proceso de reactivación?	Categoría P2P, Foto de perfil, Tarjeta de propiedad, Licencia, SOAT, Categoría Taxi, Foto de perfil, Tarjeta de propiedad, Tarjeta de operación, Licencia, SOAT
4	Indica, ¿cuáles son los documentos que se deben validar en el RUNT? (Para todas las categorías)	Soat y tecnomecanica para las dos categorías, para taxi de valida pólizas de seguros. Siempre se debe validar el numero Licencia de transito
\.


--
-- TOC entry 4929 (class 0 OID 16390)
-- Dependencies: 220
-- Data for Name: Users; Type: TABLE DATA; Schema: test; Owner: postgres
--

COPY test."Users" ("Id", "Nombre") FROM stdin;
1	Pepito Pérez
2	Juan Garcés
3	Juanita López
\.


--
-- TOC entry 4942 (class 0 OID 0)
-- Dependencies: 225
-- Name: Answers_Id_seq; Type: SEQUENCE SET; Schema: test; Owner: postgres
--

SELECT pg_catalog.setval('test."Answers_Id_seq"', 1, false);


--
-- TOC entry 4943 (class 0 OID 0)
-- Dependencies: 226
-- Name: Attempts_Id_seq; Type: SEQUENCE SET; Schema: test; Owner: postgres
--

SELECT pg_catalog.setval('test."Attempts_Id_seq"', 16, true);


--
-- TOC entry 4944 (class 0 OID 0)
-- Dependencies: 224
-- Name: Questions_Id_seq; Type: SEQUENCE SET; Schema: test; Owner: postgres
--

SELECT pg_catalog.setval('test."Questions_Id_seq"', 4, true);


--
-- TOC entry 4945 (class 0 OID 0)
-- Dependencies: 227
-- Name: Users_Id_seq; Type: SEQUENCE SET; Schema: test; Owner: postgres
--

SELECT pg_catalog.setval('test."Users_Id_seq"', 3, true);


--
-- TOC entry 4778 (class 2606 OID 16432)
-- Name: Answers Answers_pkey; Type: CONSTRAINT; Schema: test; Owner: postgres
--

ALTER TABLE ONLY test."Answers"
    ADD CONSTRAINT "Answers_pkey" PRIMARY KEY ("Id");


--
-- TOC entry 4776 (class 2606 OID 16411)
-- Name: Attempts Attempts_pkey; Type: CONSTRAINT; Schema: test; Owner: postgres
--

ALTER TABLE ONLY test."Attempts"
    ADD CONSTRAINT "Attempts_pkey" PRIMARY KEY ("Id");


--
-- TOC entry 4774 (class 2606 OID 16404)
-- Name: Questions Questions_pkey; Type: CONSTRAINT; Schema: test; Owner: postgres
--

ALTER TABLE ONLY test."Questions"
    ADD CONSTRAINT "Questions_pkey" PRIMARY KEY ("Id");


--
-- TOC entry 4772 (class 2606 OID 16396)
-- Name: Users Users_pkey; Type: CONSTRAINT; Schema: test; Owner: postgres
--

ALTER TABLE ONLY test."Users"
    ADD CONSTRAINT "Users_pkey" PRIMARY KEY ("Id");


--
-- TOC entry 4780 (class 2606 OID 16438)
-- Name: Answers Attempt_id; Type: FK CONSTRAINT; Schema: test; Owner: postgres
--

ALTER TABLE ONLY test."Answers"
    ADD CONSTRAINT "Attempt_id" FOREIGN KEY ("Attempt_id") REFERENCES test."Attempts"("Id") NOT VALID;


--
-- TOC entry 4781 (class 2606 OID 16433)
-- Name: Answers Question_id; Type: FK CONSTRAINT; Schema: test; Owner: postgres
--

ALTER TABLE ONLY test."Answers"
    ADD CONSTRAINT "Question_id" FOREIGN KEY ("Question_id") REFERENCES test."Questions"("Id") NOT VALID;


--
-- TOC entry 4779 (class 2606 OID 16412)
-- Name: Attempts User_Id; Type: FK CONSTRAINT; Schema: test; Owner: postgres
--

ALTER TABLE ONLY test."Attempts"
    ADD CONSTRAINT "User_Id" FOREIGN KEY ("User_id") REFERENCES test."Users"("Id");


-- Completed on 2026-01-19 19:14:30

--
-- PostgreSQL database dump complete
--

\unrestrict bwbxFAG0LGsk0dzkB4uBYB0zUrHjQIHyUR9A7yuiyqmZeF2PZagKN3aldFSSb8t

