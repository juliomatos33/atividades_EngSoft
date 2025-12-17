from flask import Flask, render_template, request
from youtube_transcript_api import YouTubeTranscriptApi
import re

app = Flask(__name__)

def extrair_video_id(url):
    match = re.search(r"(?:v=|youtu.be/)([\w-]+)", url)
    return match.group(1) if match else None

def gerar_audiodescricao(transcricao):
    # Aqui você pode integrar uma IA (GPT, Gemini, etc)
    descricao = (
        "Audiodescrição do vídeo: "
        "O vídeo apresenta cenas que acompanham o conteúdo falado. "
        "A seguir, uma descrição baseada no áudio e contexto do vídeo. "
    )

    resumo = " ".join(transcricao[:5])
    return f"{descricao} {resumo}"

@app.route('/', methods=['GET', 'POST'])
def index():
    descricao = None
    erro = None

    if request.method == 'POST':
        url = request.form['url']
        video_id = extrair_video_id(url)

        if not video_id:
            erro = "Link inválido do YouTube."
        else:
            try:
                transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=['pt', 'pt-BR', 'en'])
                textos = [item['text'] for item in transcript]
                descricao = gerar_audiodescricao(textos)
            except Exception:
                erro = "Não foi possível obter a legenda deste vídeo."

    return render_template('index.html', descricao=descricao, erro=erro)

if __name__ == '__main__':
    app.run(debug=True)

