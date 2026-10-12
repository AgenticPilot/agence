# Mise en forme du code dans vos messages

Humain lit vos commentaires, vos QCM et vos réponses dans l'interface Paperclip, qui affiche le Markdown. Un extrait de code mal formaté y est illisible.

- **Tout extrait de plusieurs lignes** va dans un bloc délimité par trois accents graves, **avec le langage** : `ts`, `tsx`, `js`, `vue`, `php`, `css`, `scss`, `html`, `json`, `yaml`, `sh`, `sql`. Jamais de code collé dans un paragraphe.
- **Un nom de fichier, de fonction, de variable, de commande ou de propriété** dans une phrase va entre accents graves simples : `useCartQuery`, `make up`, `images.remotePatterns`.
- **Un extrait court et ciblé** : les lignes utiles, pas le fichier entier. Indiquez le chemin et les numéros de ligne au-dessus du bloc.
- **Une citation de documentation**, en anglais ou en français, va dans une citation Markdown (`>`), séparée du code.
- **Dans un QCM**, chaque question est numérotée, son extrait de code est dans son propre bloc, et les choix de réponse sont sur des lignes séparées, après le bloc.
- Un diff proposé va dans un bloc `diff`, avec les lignes `-` et `+`.
