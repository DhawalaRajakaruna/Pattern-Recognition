from nbconvert import LatexExporter
import os

notebook_filename = "assignmnet.ipynb"

latex_exporter = LatexExporter()
body, resources = latex_exporter.from_filename(notebook_filename)

# Save the LaTeX file
with open("output.tex", "w", encoding="utf-8") as f:
    f.write(body)

# Save the images separately (if any)
if "outputs" in resources:
    os.makedirs("images", exist_ok=True)
    for img_name, img_data in resources['outputs'].items():
        with open(os.path.join("images", img_name), "wb") as f:
            f.write(img_data)
