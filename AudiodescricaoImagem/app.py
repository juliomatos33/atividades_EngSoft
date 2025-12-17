from flask import Flask, render_template, request
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def gerar_audiodescricao_fake(caminho_imagem):
    # Aqui você pode integrar uma IA real depois
    return (
        "A imagem mostra uma pessoa em pé ao ar livre, "
        "durante o dia, com iluminação natural. "
        "Ela parece estar em um ambiente urbano."
    )

@app.route('/', methods=['GET', 'POST'])
def index():
    descricao = None
    imagem_url = None

    if request.method == 'POST':
        imagem = request.files['imagem']
        if imagem:
            filename = secure_filename(imagem.filename)
            caminho = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            imagem.save(caminho)

            imagem_url = caminho
            descricao = gerar_audiodescricao_fake(caminho)

    return render_template(
        'index.html',
        descricao=descricao,
        imagem_url=imagem_url
    )

if __name__ == '__main__':
    app.run(debug=True)

