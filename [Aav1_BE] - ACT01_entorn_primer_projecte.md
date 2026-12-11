## Part 5 — Ús de la IA (obligatori)

### Tasca per a la IA

Demana a la IA (Claude, ChatGPT o similar) el següent:

> "Genera un model Django de nom `Llibre` per a un llibre d'una biblioteca. Ha de tenir: títol, autor, any de publicació, ISBN (únic), gènere (amb opcions: ficció, no ficció, tècnic, infantil) i disponible (booleà). Afegeix el mètode __str__."

Copia el codi generat al fitxer `catalog/models.py`.

### Preguntes de reflexió (contestar aqui mateix)

1. Quin tipus de camp ha usat la IA per a `any_publicacio`? Per què creus que és el millor o si n'hi ha un de millor?

   >Ha utilitzat `PositiveIntegerField`, perquè l'any de publicació és un nombre enter positiu. Una alternativa millor podria ser `PositiveSmallIntegerField`, ja que un any no necessita un rang de valors tan gran. Normalment solament són 4 digits.
2. Quin valor per defecte ha posat la IA al camp `disponible`? Té sentit per a una biblioteca?

   >Ha posat `default=True`. Sí, té sentit perquè quan s'afegeix un llibre a la biblioteca, normalment està disponible per ser prestat.

3. Com hauries de modificar el codi per afegir un camp `data_addicio` que es posi automàticament quan s'afegeix un llibre?

   >Afegiria el camp `data_addicio = models.DateField(auto_now_add=True)`. D'aquesta manera, es guarda automàticament la data en què es crea el llibre.

4. Executa `makemigrations` i `migrate`. Quin SQL s'ha executat? (Pista: mira la carpeta `migrations/`)

   >Django genera una migració que crea la taula `catalog_llibre` amb tots els camps del model. També crea una clau primària `id` automàticament i aplica la restricció `UNIQUE` al camp ISBN.

> Enllaços que es recomana cosultar: [models](https://docs.djangoproject.com/en/6.1/topics/db/models/#field-types) i [camps/Fields](https://docs.djangoproject.com/en/6.1/ref/models/fields/#module-django.db.models.fields)