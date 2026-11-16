# -*- coding: utf-8 -*-
"""GUIDA-SVILUPPO: scrive le categorie del blog (IT in _data/categorie.json, EN in _data/i18n/en/categorie.json).
Uso: python automation/crea_categorie_blog.py   poi   python automation/permalink_articoli.py --apply
Scrive UTF-8 senza BOM e ensure_ascii=False (vedi docs/ERRORI_NOTI.md punto 23). Stesso ordine IT/EN. Idempotente."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# (nome IT, descrizione IT, nome EN, descrizione EN)
C = [
 ("Arte Antica e Barocca","Dai maestri antichi al Barocco: le radici della pittura occidentale","Ancient and Baroque Art","From the old masters to the Baroque: the roots of Western painting"),
 ("Arte Medievale e Gotica","Affreschi, miniature e cattedrali: mille anni di arte tra fede e simbolo","Medieval and Gothic Art","Frescoes, miniatures and cathedrals: a thousand years of art between faith and symbol"),
 ("Rinascimento","L'epoca di Leonardo, Michelangelo e Raffaello: la riscoperta della prospettiva e dell'uomo al centro dell'arte","Renaissance","The age of Leonardo, Michelangelo and Raphael: perspective rediscovered and man at the centre of art"),
 ("Neoclassicismo","Il ritorno all'ordine e alla bellezza classica tra Settecento e Ottocento","Neoclassicism","The return to order and classical beauty between the 18th and 19th centuries"),
 ("Romanticismo","Il ponte tra classicismo e modernità: emozione, natura e sublime","Romanticism","The bridge between classicism and modernity: emotion, nature and the sublime"),
 ("Impressionismo","Monet, Renoir e la luce colta al volo: la pittura esce dall'atelier","Impressionism","Monet, Renoir and light caught on the fly: painting leaves the studio"),
 ("Art Nouveau e Liberty","Linee sinuose, natura e decorazione: l'arte entra nella vita di tutti i giorni","Art Nouveau and Liberty Style","Flowing lines, nature and decoration: art enters everyday life"),
 ("Fauvismo","Matisse e Derain: il colore sfrenato che ha aperto la strada alle avanguardie del Novecento","Fauvism","Matisse and Derain: the wild colour that opened the way to the 20th-century avant-gardes"),
 ("Cubismo","Picasso e Braque frammentano la forma: la rivoluzione geometrica del Novecento","Cubism","Picasso and Braque break up form: the geometric revolution of the 20th century"),
 ("Futurismo","Velocità, macchine e modernità: l'avanguardia italiana di Boccioni e Balla","Futurism","Speed, machines and modernity: the Italian avant-garde of Boccioni and Balla"),
 ("Dadaismo","Duchamp e l'arte come provocazione: il rifiuto di ogni regola","Dada","Duchamp and art as provocation: the rejection of every rule"),
 ("Surrealismo","Dalì, Magritte e l'arte dell'inconscio: sogni, simboli e immagini impossibili","Surrealism","Dalí, Magritte and the art of the unconscious: dreams, symbols and impossible images"),
 ("Espressionismo Astratto","Pollock, Rothko e la scuola di New York: gesto, colore e pittura senza figura","Abstract Expressionism","Pollock, Rothko and the New York School: gesture, colour and painting without figures"),
 ("Arte Moderna","Da Impressionismo a Pop Art: la rivoluzione visiva tra Otto e Novecento","Modern Art","From Impressionism to Pop Art: the visual revolution of the 19th and 20th centuries"),
 ("Pop Art","Warhol, Lichtenstein e la cultura di massa trasformata in arte","Pop Art","Warhol, Lichtenstein and mass culture turned into art"),
 ("Arte Concettuale","Quando l'idea conta più dell'oggetto: dagli anni Sessanta a oggi","Conceptual Art","When the idea matters more than the object: from the 1960s to today"),
 ("Arte Contemporanea","Le tendenze e i movimenti artistici dal secondo dopoguerra a oggi","Contemporary Art","Trends and artistic movements from the post-war period to today"),
 ("Street Art e Arte Urbana","Da Banksy ai muralisti contemporanei: la città come galleria a cielo aperto","Street Art and Urban Art","From Banksy to contemporary muralists: the city as an open-air gallery"),
 ("Fotografia d'Arte","Dai pionieri dell'Ottocento ai grandi autori contemporanei: quando l'immagine diventa opera","Art Photography","From 19th-century pioneers to great contemporary authors: when the image becomes a work of art"),
 ("Scultura","Dal marmo al bronzo fino alle installazioni: la forma nello spazio","Sculpture","From marble to bronze to installations: form in space"),
 ("Arte Digitale","Digital art, pixel art e arte generativa: la creatività nell'era del software","Digital Art","Digital art, pixel art and generative art: creativity in the age of software"),
 ("Ukiyo-e","La stampa giapponese che ha rivoluzionato l'arte occidentale","Ukiyo-e","The Japanese print that revolutionised Western art"),
]
def w(p, d):
    p = os.path.join(R, p); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
w("_data/categorie.json", [{"nome":"blog","descrizione":"Novità, approfondimenti e dietro le quinte"}] + [{"nome":a,"descrizione":b} for a,b,_,_ in C])
w("_data/i18n/en/categorie.json", [{"nome":"blog","descrizione":"News, insights and behind the scenes"}] + [{"nome":c,"descrizione":d} for _,_,c,d in C])
print("OK", len(C), "categorie")
