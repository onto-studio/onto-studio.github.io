from html import escape
B="https://onto-studio.github.io/"
P=[("onto-studio","onto-studio","Filosofía de la mente, lógica y juegos para pensar con las manos."),
("onto","onto","La bandada de onto-studio, en su versión inquietante."),
("ontoterrorista","onto-studio","Un tren, una pantalla que se quiebra y una breve biografía filosófica."),
("logica-advance","Lógica Advance","Lógica formal con deducción natural al estilo Fitch."),
("logic-advance","Logic Advance","Formal logic with Fitch-style natural deduction, in English."),
("logica","Lógica por Árboles","Lógica formal con árboles semánticos."),
("logic-tableaux","Logic Tableaux","Formal logic with semantic tableaux."),
("logica-axiomatica","Lógica Axiomática","Lógica formal con el cálculo axiomático de Hilbert."),
("falacia-advance","Falacia Advance","Aprende a detectar falacias formales e informales."),
("metafisica-advance","Metafísica Advance","Juego de rol para aprender metafísica."),
("algebra-codice","El Códice de Álgebra","Álgebra universitaria con problemas y demostraciones."),
("epistemia","Epistemia","Juego 3D de bloques para aprender epistemología y filosofía de la ciencia."),
("neuroanatomia","Neuroatlas","Atlas interactivo de neuroanatomía funcional en 3D."),
("lingua-latina","Lingua Latina","Aprende latín capítulo a capítulo."),
("ruso","Aprende ruso","Diálogos por niveles, gramática y repetición espaciada."),
("aprendiendo-ajedrez","Aprendiendo Ajedrez","Ajedrez para niños y niñas."),
("entrenador-pgn","Entrenador PGN","Entrena partidas de ajedrez con repetición espaciada."),
("math-finanza","Todo lo que necesitas para entender los mercados","Introducción a los mercados financieros.")]
li="\n".join(f'<li><a href="/{s}/"{" lang=en" if s in("logic-advance","logic-tableaux") else ""}>{escape(t)}</a><p>{escape(d)}</p></li>' for s,t,d in P)
open("index.html","w",encoding="utf-8",newline="\n").write(f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="google-site-verification" content="iINACpux6LsYcdETPFmOhOFy8FFhmSolV8O5rto0yFM">
<title>onto-studio: juegos y aplicaciones de lógica, filosofía e idiomas</title>
<meta name="description" content="Todos los proyectos de onto-studio: juegos de lógica, metafísica y falacias, un atlas de neuroanatomía, latín, ruso, álgebra y ajedrez.">
<link rel="canonical" href="{B}">
<style>
body{{margin:0;background:#0b0b0b;color:#e8e6e1;font:18px/1.5 Georgia,serif}}
main{{max-width:40rem;margin:0 auto;padding:4rem 1.25rem}}
h1{{font-size:2.5rem;font-weight:400;margin:0 0 2rem}}
ul{{list-style:none;margin:0;padding:0}}
li{{padding:1rem 0;border-top:1px solid #333}}
a{{color:inherit;font-size:1.25rem;text-underline-offset:.2em}}
p{{margin:.25rem 0 0;color:#aaa}}
</style>
</head>
<body><main><h1>onto-studio</h1><ul>
{li}
</ul></main></body>
</html>
''')
open("sitemap.xml","w",encoding="utf-8",newline="\n").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{B}{x}</loc></url>\n" for x in [""]+[s+"/" for s,_,_ in P])+"</urlset>\n")
