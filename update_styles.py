from pathlib import Path
path = Path('styles.css')
text = path.read_text()
needle = " .brand-mark {\n  width: 48px;"
if needle not in text:
    raise SystemExit('needle not found')
replacement = " .brand-mark {\n  width: 48px;\n  height: 48px;\n  border-radius: 14px;\n  display: inline-flex;\n  align-items: center;\n  justify-content: center;\n  background: var(--logo-gradient);\n  color: #fff;\n  font-weight: 700;\n  box-shadow: 0 20px 40px rgba(15, 23, 42, 0.25);\n}\n\n.brand-text {\n  background: var(--gradient);\n  -webkit-background-clip: text;\n  color: transparent;\n  font-size: 1.1rem;\n  display: block;\n}\n"
text = text.replace(" .brand-mark {\n  width: 48px;\n", replacement, 1)
path.write_text(text)
