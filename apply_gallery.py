from pathlib import Path
path = Path('index.html')
text = path.read_text()
needle = '    <main>'
insert = "    <section class=\"section image-gallery\">\n      <h2>Real clinic moments</h2>\n      <div class=\"gallery-grid\">\n        <figure>\n          <img src=\"images/clinic-team.jpg\" alt=\"Friendly dentist hugging a child\">\n          <figcaption>A caring hug from our hygienist.</figcaption>\n        </figure>\n        <figure>\n          <img src=\"images/toy-shelf.jpg\" alt=\"Shelves filled with toys and books\">\n          <figcaption>Playful waiting corner for siblings.</figcaption>\n        </figure>\n        <figure>\n          <img src=\"images/operator-chair.jpg\" alt=\"Bright treatment setup\">\n          <figcaption>Modern chair with calming yellow walls.</figcaption>\n        </figure>\n        <figure>\n          <img src=\"images/signboard.jpg\" alt=\"Kids Dental Care colorful facade\">\n          <figcaption>Vibrant facade that welcomes families.</figcaption>\n        </figure>\n      </div>\n    </section>\n\n"
if needle not in text:
    raise SystemExit('needle not found')
text = text.replace(needle, insert + needle, 1)
path.write_text(text)
