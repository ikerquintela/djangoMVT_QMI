### Preguntes de reflexió (contestar aquí mateix)

1. Quina diferència hi ha entre `CharField` i `TextField`? Per què `descripcio` és un `TextField`?

   > `CharField` s'utilitza per a cadenes amb una longitud màxima definida; `TextField` és més adequat per a text llarg. `descripcio` és un `TextField` perquè pot contenir descripcions extenses.

2. Què creus que passa si intentes crear dos llibres amb el mateix `isbn`?

   > La base de dades rebutja el segon llibre perquè `isbn` és únic i genera un error d'integritat.

3. Quin paràmetre has fet servir a `data_addicio` per omplir-lo automàticament? Quina diferència hi ha entre `db_default` i `auto_now_add`? (Pista: qui posa la data en cada cas quan insereixes una fila des del pgAdmin?)  

   > S'ha fet servir `db_default=TransactionNow()`. `db_default` crea un valor per defecte a la base de dades, així que també s'aplica en inserir des de pgAdmin. `auto_now_add`, en canvi, l'aplica Django quan crea el registre; no s'aplica a una inserció directa des de pgAdmin.

4. Quin tipus de columna ha creat PostgreSQL per a `any_publicacio` i per a `genere`? (Mira-ho al pgAdmin.)  

   > `any_publicacio` és una columna `integer` (amb restricció perquè el valor no sigui negatiu) i `genere` és `character varying(20)`.
---