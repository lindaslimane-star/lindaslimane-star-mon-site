"""Génère demo.html (aperçu local) et sections/r92-regrowth.liquid (section Shopify) depuis src/module.html."""
import pathlib
root = pathlib.Path(__file__).parent
mod = (root / "src/module.html").read_text()

demo = mod
for k, v in {"POSTER_START": "media/poster-start.jpg", "POSTER_END": "media/poster-end.jpg",
             "VIDEO_WEBM": "media/r92-regrowth.webm", "VIDEO_MP4": "media/r92-regrowth.mp4"}.items():
    demo = demo.replace("{{" + k + "}}", v)
(root / "demo.html").write_text(
    '<!doctype html><html lang="fr"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>R92 module repousse</title>'
    '<style>body{margin:0;background:#fff;padding:48px 16px}</style></head><body>\n'
    + demo + '\n</body></html>\n')

liq = mod
for k, v in {"POSTER_START": "{{ section.settings.poster_start | image_url: width: 600 }}",
             "POSTER_END": "{{ section.settings.poster_end | image_url: width: 600 }}",
             "VIDEO_WEBM": "{{ section.settings.video_webm }}",
             "VIDEO_MP4": "{{ section.settings.video_mp4 }}"}.items():
    liq = liq.replace("{{" + k + "}}", v)
for i, (txt, sid) in enumerate([("Cheveux plus forts", "up_1"), ("Plus longs", "up_2"), ("Plus épais", "up_3"),
                                  ("Moins de casse", "down_1"), ("Moins de chute", "down_2")]):
    liq = liq.replace(">" + txt + "<", ">{{ section.settings.label_" + sid + " | escape }}<", 1)
schema = '''
{% schema %}
{
  "name": "R92 · Repousse animée",
  "tag": "section",
  "class": "r92-rg-section",
  "settings": [
    { "type": "url", "id": "video_webm", "label": "Vidéo WebM (URL Fichiers Shopify)" },
    { "type": "url", "id": "video_mp4",  "label": "Vidéo MP4 (URL Fichiers Shopify)" },
    { "type": "image_picker", "id": "poster_start", "label": "Image de départ (avant lecture)" },
    { "type": "image_picker", "id": "poster_end",   "label": "Image finale (mouvement réduit)" },
    { "type": "text", "id": "label_up_1",   "label": "Courbe montante · 1", "default": "Cheveux plus forts" },
    { "type": "text", "id": "label_up_2",   "label": "Courbe montante · 2", "default": "Plus longs" },
    { "type": "text", "id": "label_up_3",   "label": "Courbe montante · 3", "default": "Plus épais" },
    { "type": "text", "id": "label_down_1", "label": "Courbe descendante · 1", "default": "Moins de casse" },
    { "type": "text", "id": "label_down_2", "label": "Courbe descendante · 2", "default": "Moins de chute" }
  ],
  "presets": [{ "name": "R92 · Repousse animée" }],
  "enabled_on": { "templates": ["product"] }
}
{% endschema %}
'''
(root / "sections").mkdir(exist_ok=True)
(root / "sections/r92-regrowth.liquid").write_text('<div class="page-width">\n' + liq + '\n</div>\n' + schema)
print("ok")
