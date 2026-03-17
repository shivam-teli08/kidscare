from pathlib import Path
path = Path('index.html')
text = path.read_text()
text = text.replace('    <section class="section services">', '    <section id="services" class="section services">')
text = text.replace('    <section class="section clinic-info">', '    <section id="clinic-info" class="section clinic-info">')
text = text.replace('    <section class="section contact">', '    <section id="contact" class="section contact">')
text = text.replace('    <section class="section blog-ideas">', '    <section id="blog" class="section blog-ideas">')
text = text.replace('    <a class="whatsapp-float" href="https://wa.me/919819947716?text=Hi%20Kids%20Dental%20Care" aria-label="Chat on WhatsApp" target="_blank" rel="noreferrer">\n    ??\n  </a>', '    <a class="whatsapp-float" href="https://wa.me/919819947716?text=Hi%20Kids%20Dental%20Care" aria-label="Chat on WhatsApp" target="_blank" rel="noreferrer">\n    &#x1F4AC;\n  </a>')
path.write_text(text)
