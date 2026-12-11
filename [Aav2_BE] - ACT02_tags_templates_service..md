# ACT02 — Tags, Templates i capa de servei (service)

## Part 1 — Preguntes de reflexió

1. Quina diferència hi ha entre `CharField` i `TextField`? Per què `descripcio` és un `TextField`?

   > `CharField` s'utilitza per a cadenes amb una longitud màxima definida; `TextField` és més adequat per a text llarg. `descripcio` és un `TextField` perquè pot contenir descripcions extenses.

2. Què creus que passa si intentes crear dos llibres amb el mateix `isbn`?

   > La base de dades rebutja el segon llibre perquè `isbn` és únic i genera un error d'integritat.

3. Quin paràmetre has fet servir a `data_addicio` per omplir-lo automàticament? Quina diferència hi ha entre `db_default` i `auto_now_add`? (Pista: qui posa la data en cada cas quan insereixes una fila des del pgAdmin?)  

   > S'ha fet servir `db_default=TransactionNow()`. `db_default` crea un valor per defecte a la base de dades, així que també s'aplica en inserir des de pgAdmin. `auto_now_add`, en canvi, l'aplica Django quan crea el registre; no s'aplica a una inserció directa des de pgAdmin.

4. Quin tipus de columna ha creat PostgreSQL per a `any_publicacio` i per a `genere`? (Mira-ho al pgAdmin.)  

   > `any_publicacio` és una columna `smallint` amb una restricció perquè el valor no sigui negatiu. `genere` és `character varying(20)`.
---

## Part 5 — Preguntes de reflexió

1. Quin tag has usat per iterar sobre la llista de llibres? Per a què serveix `{% empty %}`?

   > `{% for llibre in llibres %}` recorre els llibres i genera una fila per a cadascun. Dins d'un `{% for %}`, el bloc `{% empty %}` es mostra quan la col·lecció és buida. En aquesta plantilla, el missatge de llista buida es mostra amb l'`{% else %}` de `{% if llibres %}`.

2. Quan uses `{% extends %}`, quin bloc has de definir perquè es mostri el contingut de la plantilla filla? Què passa si no el defineixes?

   > La plantilla filla defineix `{% block content %}` perquè el seu contingut aparegui dins del `<main>` de `base.html`. Si la filla omet el bloc, Django manté el contingut que la plantilla base defineix per a aquell bloc. En aquest cas, el `<main>` queda buit.

3. Com s'obté el paràmetre? Quina diferència hi ha entre `request.GET.get()` i `request.GET['clau']`?

   > La vista fa servir `request.GET.get('genere', '')`. Si falta la clau, `.get()` retorna el valor per defecte que li passes (`''` en aquest cas, o `None` si no n'indiques cap). Amb `request.GET['genere']`, una clau absent provoca `MultiValueDictKeyError`, que és una subclasse de `KeyError`. [Documentació de Django sobre `QueryDict`](https://docs.djangoproject.com/en/5.1/ref/request-response/#django.http.QueryDict.get)

4. Com es mostren tots els llibres si no s'especifica cap gènere?

   > Quan `genere` és buit o falta a la URL, la vista crida `obtenir_tots_els_llibres()`. L'opció «Tots els gèneres» del formulari envia el valor buit. Quan s'envia un gènere, la vista crida `obtenir_llibres_per_genere(genere)`.

## Lliurament

- Repositori [djangoMVT_QMI](https://github.com/ikerquintela/djangoMVT_QMI)
- Enllaç del vídeo pendent d'afegir.

### Llista de comprovació per a la issue

- [ ] El model `Llibre` té tots els camps i tipus demanats i les migracions estan aplicades i pujades a GitHub.
- [ ] Hi ha 5 llibres de prova a la BD afegits des del pgAdmin.
- [x] La plantilla base funciona amb `extends` i `include`.
- [x] La pàgina d'inici mostra les estadístiques reals de la BD.
- [x] La llista de llibres mostra tots els camps i el tag `{% if %}`.
- [x] El filtre per gènere funciona.
- [x] Existeix `services.py` i `repository.py` amb la separació correcta.
- [x] El fitxer de l'activitat conté les respostes a les preguntes.
- [ ] La branca `mvt_Aav2` és a GitHub i s'ha fusionat a la branca `main`.
- [ ] Enllaç del vídeo entregat.
